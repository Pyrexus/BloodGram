# Changelog

## 0.1.0

The first release, for Blood 0.0.28.

**Bots** (`bloodgram`): all 194 methods and 426 types of Bot API 10.5; routes, filters, conversations and scenes, hooks; long polling and webhooks; HTML and MarkdownV2; keyboards, albums, deep links, Mini App and login checks, translations. Conversations are kept in memory, files, SQLite, Redis or PostgreSQL.

**User accounts and bots over MTProto** (`bloodgram.client`): login by phone code, password, QR code or bot token; sessions; updates with recovery of missed ones; all of Kurigram's high-level methods that make sense in Blood; parallel uploads and downloads; SOCKS and MTProxy. Any function of layer 238 can be called through `bloodgram.tl.Api`.

**Tests without Telegram**: `Bot.Mock` answers from a script and `Bot.World` simulates chats, messages, members and files.

### What was tried, and what was not

- With the real Telegram: a bot over HTTPS and over MTProto, its login, file IDs, uploads and downloads.
- Only against scripted answers: logging in a user account, most methods, content servers (CDN), MTProxy and other proxies.
- Not tried: the hidden password prompt and Ctrl+C in a real terminal.

### Known limits

- Blood is a pre-alpha language and its cryptography is unaudited. Do not trust BloodGram with an important account.
- No voice or video calls, no secret chats, no MongoDB storage. Handlers cannot be added while the program runs.
