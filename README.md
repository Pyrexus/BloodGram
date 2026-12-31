# BloodGram

[![CI](https://github.com/Pyrexus/BloodGram/actions/workflows/ci.yml/badge.svg)](https://github.com/Pyrexus/BloodGram/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Pyrexus/BloodGram)](https://github.com/Pyrexus/BloodGram/releases)
[![Bot API](https://img.shields.io/badge/Bot%20API-10.5-26A5E4?logo=telegram&logoColor=white)](https://core.telegram.org/bots/api)
[![Blood](https://img.shields.io/badge/Blood-0.0.28-B00020)](https://github.com/anomalyco/blood)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A complete Telegram library for the [Blood](https://github.com/anomalyco/blood) language: a bot framework on the Bot API, and an MTProto client for bots and user accounts.

[Installation](docs/install.md) · [Bot guide](docs/guide.md) · [Client guide](docs/client.md) · [Examples](examples/src) · [Changelog](CHANGELOG.md)

## Features

**Bot framework**

- All 194 methods and 426 types of Bot API 10.5, with typed errors
- Routes and composable filters, multi-step conversations, hooks
- Long polling and webhooks
- Conversation storage in memory, files, SQLite, Redis or PostgreSQL
- HTML and MarkdownV2, keyboards, albums, deep links, Mini App validation, translations
- Rate limiting and automatic retries

**MTProto client**

- Login by phone code, two-step password, QR code or bot token
- Every function of API layer 238, with short forms for common tasks
- Updates with recovery of missed ones
- Parallel uploads and downloads
- SOCKS4, SOCKS5, HTTP and MTProxy

**Testing**

- `Bot.Mock` answers requests from a script
- `Bot.World` simulates chats, messages, buttons and group members, without a network

## Quick start

Add BloodGram to your project as described in [Installation](docs/install.md), then write a bot:

```blood
layer Echo: bloodgram.App needs { bloodgram.Bot, bloodgram.Storage } {
    fn routes() -> Vec<bloodgram.Route> {
        [
            bloodgram.Route.message("start", bloodgram.Filter.command("start")),
            bloodgram.Route.message("echo", bloodgram.Filter.content("text")),
        ]
    }

    fn handle(mut ctx: bloodgram.Context) fails { bloodgram.BotError, bloodgram.StorageError, bloodgram.AppError, bloodgram.Skip } {
        let .Some(m) = ctx.message() else { return }
        let _ = match ctx.route {
            "start" => m.answer("Hello! Send me something.")?,
            _ => m.answer(ctx.text())?,
        }
    }
}

pub fn main() fails { bloodgram.BotError, bloodgram.AppError } {
    provide { tls.awslc.Sys, tls.awslc.Live, http.Client.Host } {
        let config = bloodgram.BotConfig.new(std.sys.Env.var("BOT_TOKEN") ?? "")
        provide { bloodgram.Bot.Live(config), bloodgram.Storage.Memory, bloodgram.Hooks.None, Echo } {
            bloodgram.run_polling()?
        }
    }
}
```

To try it from a clone of this repository, with a token from [@BotFather](https://t.me/BotFather):

```sh
BOT_TOKEN=<token> blood run examples.echo.main
```

### User accounts

The client is built the same way. This account answers its own `.ping`:

```blood
layer Ping: bloodgram.client.ClientApp needs { bloodgram.client.Client, bloodgram.tl.Api, std.sys.Random } {
    fn routes() -> Vec<bloodgram.client.ClientRoute> { [bloodgram.client.ClientRoute.message("ping", bloodgram.client.ClientFilter.commands(["ping"], ".").and(.Outgoing))] }

    fn handle(mut ctx: bloodgram.client.ClientContext) fails { bloodgram.tl.ApiError, bloodgram.client.PeerError, bloodgram.client.TransferError, bloodgram.MarkupError, bloodgram.AppError, bloodgram.Skip } {
        let _ = ctx.answer("pong")?
    }
}
```

The [client guide](docs/client.md) covers login, sessions and proxies. You need an `api_id` and `api_hash` from [my.telegram.org](https://my.telegram.org).

### Testing a bot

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

## Packages

Use only what you need; a bot does not compile the MTProto code.

| Package | Folder | Purpose |
|---|---|---|
| `bloodgram` | [bot](bot) | Bot API and framework |
| `bloodgram.client` | [client](client) | MTProto client |
| `bloodgram.mtproto` | [mtproto](mtproto) | Encryption, transports and connections |
| `bloodgram.tl` | [tl](tl) | Generated types and functions of Telegram's API |
| `bloodgram.sqlite`, `bloodgram.redis`, `bloodgram.postgres` | [storage](storage) | Storage backends |

## Status

BloodGram is at 0.1.0, and its API may still change. Every change runs the full test suite. Bot login, file IDs, uploads and downloads were also verified against the real Telegram; user account login has only been tested against scripted servers.

Blood is a pre-alpha language and the cryptography here is unaudited. Do not use BloodGram with an account you cannot afford to lose. Calls and secret chats are not supported.

## Development

```sh
blood check
blood test --skip-tag live --skip-tag database --skip-tag real
```

The skipped tests need Telegram's servers, databases or a bot token; CI covers them. The API types are generated from [schema](schema) by the scripts in [tools/gen](tools/gen). [Architecture](docs/architecture.md) describes how the packages fit together. Bug reports and pull requests are welcome.

## License

[MIT](LICENSE). `schema/telegram_api.tl` comes from [TDLib](https://github.com/tdlib/td) under the [Boost Software License 1.0](schema/telegram_api.LICENSE.txt).
