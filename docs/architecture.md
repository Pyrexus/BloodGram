# Architecture

BloodGram is one workspace with several packages, so a bot does not pull in databases or MTProto code it does not use.

```
your App layer                 your ClientApp layer
      |                                |
bloodgram                      bloodgram.client
routes, filters, Bot API       logins, updates, files, methods
      |                                |
    HTTPS                      bloodgram.tl + bloodgram.mtproto
      |                                |
api.telegram.org               Telegram data centers
```

| Folder | Package | Depends on |
|---|---|---|
| `bot/` | `bloodgram` | `http`, `regex`; programs add `tls.awslc` |
| `tl/` | `bloodgram.tl` | none |
| `mtproto/` | `bloodgram.mtproto` | none |
| `client/` | `bloodgram.client` | the three above |
| `storage/` | `bloodgram.sqlite`, `.redis`, `.postgres` | `bloodgram`, Blood's database packages |
| `examples/` | runnable programs | |
| `tools/`, `schema/` | generators and their input | |

Tests sit beside the code as `*_tests.blood`.

## How an update travels

**Bot:** polling or webhook, `Update`, `Hooks.before`, the first route that accepts it, `App.handle`.

**Client:** socket, transport frame, decryption and security checks, containers. Answers wake the call that waits for them; updates pass gap recovery, then `ClientHooks.before`, the routes and `ClientApp.handle`.

## Why it is built this way

- **An app is a layer with `routes()` and `handle()`.** Blood cannot store a function that needs services or can fail, so routes and filters are data and one function handles what they accept.
- **Services are provided by the program.** `Bot.Live`, `Bot.Mock` and `Bot.World` are interchangeable, and so are networks and storages.
- **Types and methods are generated and committed.** CI fails when they differ from the schema.
- **Unknown data does not break a program.** A Bot API type that this version does not know becomes `Unknown` and keeps its JSON.
- **`bloodgram.mtproto` carries API objects as bytes.** The connection does not change when the API layer does.
- **One thread per data center.** A slow data center does not hold up the others. `start_network` is a plain function because Blood refuses layers with state that start threads.
- **The cryptography is written in Blood**, on top of the hashes in `std.crypto`. It is unaudited, and its AES does not run in constant time.
- **Every package has its own folder.** Blood can only install packages from Git with their siblings that way.
