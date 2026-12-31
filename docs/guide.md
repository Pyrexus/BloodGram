# Writing a bot

Every piece of code here is a part of a program in [examples/src](../examples/src), and those are compiled with every change. Every Bot API method has the name it has in Telegram's documentation, in snake case: `sendMessage` is `Bot.send_message`.

## Routes and the handler

A bot is a layer of the service `App`. `routes()` lists what the bot waits for, and `handle` gets each update that a route took. The first route that accepts an update takes it.

```blood
fn routes() -> Vec<bloodgram.Route> {
    [
        bloodgram.Route.message("menu", bloodgram.Filter.command("start")),
        bloodgram.Route.callback("pick", bloodgram.Filter.callback("size")),
    ]
}
```

`ctx.route` is the name of the route. `ctx.args()` holds the text after a command, and `ctx.matches` the groups of a regular expression or the parts of a button's data: `size:s` gives `s`.

Filters can be joined with `.and`, `.or` and `.not`. A handler that fails with `Skip` passes the update on to the next route.

## Starting it

```blood
let config = bloodgram.BotConfig.new(std.sys.Env.var("BOT_TOKEN") ?? "")
let defaults = bloodgram.BotDefaults { parse_mode: .Some(bloodgram.ParseMode.HTML) }
provide {
    bloodgram.Bot.Live(config), bloodgram.Bot.Throttle(bloodgram.ThrottleOptions {}), bloodgram.Bot.Retry(bloodgram.RetryOptions {}), bloodgram.Bot.Defaults(defaults),
    bloodgram.Storage.Memory, bloodgram.Hooks.None, Menu,
} {
    bloodgram.run_polling(bloodgram.PollingOptions { dispatch: bloodgram.DispatchOptions { answer_callbacks: true } })?
}
```

`provide` decides what the bot runs on. The layers after `Bot.Live` are optional:

- `Bot.Throttle` keeps to Telegram's limits for messages.
- `Bot.Retry` waits when Telegram asks for a pause. After a lost connection it repeats only requests that read, as repeating others could send a message twice.
- `Bot.Defaults` fills in settings such as the parse mode, unless a call sets them.

`run_webhook` takes the place of `run_polling` for a bot that Telegram should call over HTTPS.

## Conversations

A conversation has a state, which is a name, and data, which is any type with `@derive(std.Json)`. Both belong to one user in one chat.

```blood
bloodgram.Route.on_enter("ask_name", "Survey.name"),
bloodgram.Route.message("name", bloodgram.Filter.content("text")).in_state("Survey.name"),
bloodgram.Route.on_enter("ask_age", "Survey.age"),
bloodgram.Route.message("age", bloodgram.Filter.regex("^[0-9]{1,3}$")).in_state("Survey.age"),
bloodgram.Route.message("bad_age", .Any).in_state("Survey.age"),
```

`ctx.enter(state)` moves on and runs the state's `on_enter` route, which asks the question. `ctx.back()` returns to the state before, and `ctx.clear()` ends the conversation:

```blood
"name" => {
    ctx.set_data(Answers { name: ctx.text() })?
    ctx.enter("Survey.age")?
},
"ask_age" => say(ctx, "How old are you? /back corrects the name.")?,
"age" => {
    let a = ctx.data<Answers>()?
    a.age = std.num.parse_i64(ctx.text()) ?? 0
    ctx.clear()?
    say(ctx, "Thank you, ${a.name}, ${a.age}.")?
},
```

Where conversations are kept is the choice of `Storage`:

| Layer | Package | Survives a restart |
|---|---|---|
| `bloodgram.Storage.Memory` | `bloodgram` | no |
| `bloodgram.Storage.File(folder)` | `bloodgram` | yes |
| `bloodgram.sqlite.Storage(path)` | `bloodgram.sqlite` | yes |
| `bloodgram.redis.Storage(config, prefix, ttl_seconds)` | `bloodgram.redis` | as the server is set up |
| `bloodgram.postgres.Storage(config)` | `bloodgram.postgres` | yes |

Redis and PostgreSQL reach their servers through Blood's own TLS and cryptography packages, which are unaudited.

## A bot in parts

Routes are ordinary lists, so each part of a larger bot can have its own, with its own handler. `guard` puts one filter before all routes of a part:

```blood
fn owner_routes(owner: i64) -> Vec<bloodgram.Route> {
    bloodgram.guard(bloodgram.Filter.user(owner), [bloodgram.Route.message("owner.ping", bloodgram.Filter.command("ping"))])
}
```

One layer joins the parts:

```blood
layer Parts(owner: i64): bloodgram.App needs { bloodgram.Bot, bloodgram.Storage } {
    fn routes() -> Vec<bloodgram.Route> {
        let all = notes_routes()
        all.append_move(owner_routes(owner))
        all
    }

    fn handle(mut ctx: bloodgram.Context) fails { bloodgram.BotError, bloodgram.StorageError, bloodgram.AppError, bloodgram.Skip } {
        if ctx.route.starts_with("notes.") { notes_handle(ctx)? } else { owner_handle(ctx)? }
    }
}
```

## Testing

`Bot.Mock` answers in Telegram's place and remembers every request. An `Actor` is a pretend user, and what they do becomes an update:

```blood
test "notes are kept, and only the owner gets a pong" {
    provide { bloodgram.Bot.Mock, bloodgram.Storage.Memory, std.sys.Stdio.Null, bloodgram.Hooks.None, Parts(7) } {
        bloodgram.MockBot.on("sendMessage", .Result(r#"{"message_id":2,"date":1,"chat":{"id":5,"type":"private"}}"#))
        let d = bloodgram.Dispatcher.new("my_bot", bloodgram.DispatchOptions {})?
        let ada = bloodgram.Actor {}
        assert d.feed(ada.writes("/add buy milk"))
        assert bloodgram.Storage.load("notes:5")? == .Some("- buy milk\n")
        assert !d.feed(ada.writes("/ping"))
        assert d.feed(bloodgram.Actor { id: 7 }.writes("/ping"))
        assert bloodgram.MockBot.calls().len() == 2
    }
}
```

`Bot.World` goes further: a small simulated Telegram that keeps the messages of every chat and refuses what Telegram would refuse, such as an edit that changes nothing.

```blood
test "the bot answers the owner in the simulated Telegram" {
    provide { bloodgram.Bot.World("my_bot"), bloodgram.Storage.Memory, std.sys.Stdio.Null, bloodgram.Hooks.None, Parts(7) } {
        let d = bloodgram.Dispatcher.new("my_bot", bloodgram.DispatchOptions {})?
        let owner = bloodgram.Actor { id: 7 }
        assert d.feed(bloodgram.World.says(owner, "/ping"))
        let seen = bloodgram.World.messages(7)
        assert seen.len() == 2
        assert seen[1].text == .Some("pong")
    }
}
```

`World.presses(ada, "Yes")` presses the newest button with that label, `World.joins` and `World.leaves` change a group, and after `World.blocks(ada)` the bot cannot write to them. What the world does not simulate, a test answers with `MockBot.on`.

## When a handler fails

The bot goes on. The failure goes to `Hooks.failed`, which prints it unless you provide a `Hooks` layer of your own. `Hooks.before` sees every update first and can drop it.
