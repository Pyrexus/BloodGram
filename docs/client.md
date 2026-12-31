# Using an account

`bloodgram.client` speaks to Telegram as an app does, over MTProto. It works with user accounts and with bots, and it can do what the Bot API cannot: read the history, join chats, see who is online. For ordinary bots the Bot API is simpler; see [Writing a bot](guide.md).

Automating a user account is at your own risk. Telegram limits and bans accounts that spam.

## Before you start

Get an `api_id` and an `api_hash` at <https://my.telegram.org>. Keep them, and the stored sessions, out of your repository. A session is as good as the password.

## Answering messages

The handler is one layer of `ClientApp`, like `App` for bots. `routes()` says what you want; `handle` gets it.

```blood
layer Ping: bloodgram.client.ClientApp needs { bloodgram.client.Client, bloodgram.tl.Api, std.sys.Random } {
    fn routes() -> Vec<bloodgram.client.ClientRoute> { [bloodgram.client.ClientRoute.message("ping", bloodgram.client.ClientFilter.commands(["ping"], ".").and(.Outgoing))] }

    fn handle(mut ctx: bloodgram.client.ClientContext) fails { bloodgram.tl.ApiError, bloodgram.client.PeerError, bloodgram.client.TransferError, bloodgram.MarkupError, bloodgram.AppError, bloodgram.Skip } {
        let _ = ctx.answer("pong")?
    }
}
```

These services stand around the client. All of them begin from the stored session:

```blood
provide {
    bloodgram.mtproto.Network.Tcp(bloodgram.mtproto.start_network(session.network_config(), session.network_keys())?),
    bloodgram.client.Centers.Local(session.dc), bloodgram.client.Online(cfg.app, cfg.device), bloodgram.client.WaitFloods(60),
    bloodgram.client.Client.Local(session.me, session.bot, session.peers.clone()),
    bloodgram.client.ClientSwitch.Local, bloodgram.client.ClientHooks.None, bloodgram.client.Ask.Console, Ping,
} {
    bloodgram.client.serve_client_with_signals(cfg, mut session, signals)?
}
```

- `start_network` starts the threads, and `Network.Tcp` ends them. Connections open with the first query to a data center.
- `Online` turns typed queries into packets, follows the account when it lives in another data center, and logs in to the others for files.
- `WaitFloods(60)` waits up to 60 seconds when Telegram asks for a pause. Without it such queries fail.
- `Ask.Console` asks for the phone number, the code and the password at the terminal. Write a layer of `Ask` to get them elsewhere. Bots set `bot_token` in the config and use `Ask.Nobody`.
- `ClientHooks` hears of starts, stops, lost connections and failed handlers.

`serve_client` stores the session every few seconds and at the end. `ClientSwitch.stop()` ends it from a handler, and `ClientSwitch.restart()` begins again. When Telegram has ended the login, it fails with `LoginError` and the next start asks for a new login.

## Calling methods

Most methods have a short form in `Client`. Chats and people are given as `Who`: `.Me`, `.Id(..)`, `.Username("name")` or `.Phone("..")`. A script without updates uses `start_client` and `stop_client`:

```blood
bloodgram.client.start_client(cfg, mut session)?
let _ = bloodgram.client.Client.send_message(.Me, std.sys.Env.var("NOTE") ?? "a note")?
for m in bloodgram.client.Client.get_chat_history(.Me, 5)? {
    if m is .Message(note) { std.sys.Stdio.eprintln(note.message) }
}
bloodgram.client.stop_client(cfg, mut session)?
```

Every method of Telegram's API is also there in its original form, for example `bloodgram.tl.Api.help_get_config(bloodgram.tl.HelpGetConfig {})?`. [parity.md](parity.md) lists the short forms and which of them are tested.

## Several accounts

Give each account services of its own and run them side by side:

```blood
// Every account has its own connections, session and switch.
std.tasks.for_n_unordered(names.len(), names.len()) { i =>
    let end = try { serve(names[i], keys)?; "stopped" } catch {
        bloodgram.client.LoginError { detail } => "failed: $detail",
        bloodgram.tl.ApiError.Rpc { code, message } => "failed: $code $message",
        _ => "failed",
    }
    std.sys.Stdio.eprintln("${names[i]} $end")
}
```

## Sessions and proxies

`SessionStore.File(dir)` keeps sessions in a folder, and `SessionStore.InStorage` keeps them in the bot storage, so also in SQLite, Redis or PostgreSQL. `session.export()` and `Session.import(line)` move a login as one line of text.

`session.network_config(proxy)` takes a SOCKS4, SOCKS5, HTTP or MTProxy server, and `ipv6: true` prefers IPv6. `Session.open(name, true)` begins a session on Telegram's test servers.

## What is missing

Calls, secret chats, and downloads from Telegram's content servers (CDN). Telegram does not send clients there that do not ask for it, so downloads work without them.
