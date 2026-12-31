# Research

Checked on 2026-12-31. Experiment code is isolated on the branch [`experiments/phase0`](https://github.com/Pyrexus/BloodGram/tree/experiments/phase0) and is not part of the library.

## Versions and sources

| Source | Version studied | Licence | Use |
|---|---|---|---|
| [Blood](https://github.com/anomalyco/blood) | 0.0.28 (source at 8dfe7ac) | MIT | language and packages |
| [Bot API](https://core.telegram.org/bots/api), [changelog](https://core.telegram.org/bots/api-changelog) | 10.5, 22 Nov 2026 | official docs | source of truth |
| [MTProto](https://core.telegram.org/mtproto), [security guidelines](https://core.telegram.org/mtproto/security_guidelines), [API terms](https://core.telegram.org/api/terms) | current | official docs | source of truth |
| [TDLib schema](https://github.com/tdlib/td/blob/master/td/generate/scheme/telegram_api.tl) | layer 238 | Boost 1.0 | generator input |
| [aiogram](https://github.com/aiogram/aiogram) | 3.34.0 (5071b9b) | MIT | feature reference |
| [Kurigram](https://github.com/kurigram-org/kurigram) | 2.2.28 (3b7d136) | LGPL-3.0-or-later | feature reference, no copying |

The studied sources were surveyed by structure, feature list and key files. They were not read line by line; each phase starts with a closer read of its own area.

## Telegram findings

- The Bot API page lists 194 methods and 426 types. The page has no official machine-readable schema, so the generator must parse its HTML or Markdown copy.
- **The schema on core.telegram.org is out of date:** it is at layer 225. TDLib is at 238 and tdesktop at 239 (GPL, so not used).
- Layer 238 has 1,803 constructors and 913 functions.
- `api.telegram.org` accepts TLS 1.3, the only version Blood supports.
- The security guidelines require checks on the DH prime, g, g_a, nonces, SHA-1 of the DH answer, msg_key, message length, session_id and msg_id. Each becomes a test.
- Every app needs its own `api_id`. Accounts using unofficial clients are watched for abuse.

## What Blood can do

| Area | Result | Evidence |
|---|---|---|
| Install | works on Windows and Linux; release hashes matched | desktop, CI |
| Tests without a C compiler | works with `--engine vm`, 2 to 8 s per run | desktop |
| HTTPS | `getMe` with an invalid token returned Telegram's 401 JSON through `http` and `tls.awslc` | CI |
| TCP | a test DC answered `req_pq_multi` with `resPQ` over the abridged transport | CI |
| JSON | 64-bit ids, unknown fields, emoji and tagged unions decode correctly | desktop, CI |
| Concurrency | `all` works in the deterministic VM; no async/await, tasks are OS threads | desktop |
| Big integers | 2048-bit modexp correct, 5.7 ms in pure Blood | CI |
| AES-256-IGE | matches OpenSSL-derived values; about 52 MB/s encrypt, 33 MB/s decrypt | CI |
| pq factoring | correct, 11 ms | CI |
| Native crypto by FFI | AWS-LC: modexp 2.3 ms, IGE 620 MB/s | CI |
| Code generation | a generator written in Blood turned the 225 schema into 8,467 lines, and an equivalent file passes a fresh `blood check` in about 10 s; planted errors are caught. Types only: no serialisers, no native build. The CI figure (0.14 s) was discarded as implausible | CI, desktop |
| Database | wrote and read a session row in a SQLite file | CI |
| Packages | `blood pkg add` from this GitHub repo, then `bloodgram.ping()`, worked | CI |

Not tested: a full auth key exchange, a real bot token or account, uploads, Redis and PostgreSQL, the webhook server, macOS, and native builds on Windows. The crypto speeds are single runs on a shared CI machine.

## Limitations and workarounds

| Limitation | Workaround |
|---|---|
| No public AES block, IGE or CTR in `std.crypto` | own implementation in Blood (proven), optional AWS-LC package (proven) |
| `BigInt` has no modular exponentiation | own Montgomery code (proven) |
| Our pure-Blood AES is not constant time; IGE cannot be processed in parallel, so a bit-sliced version would be slow | recommend the native cipher for user accounts |
| A function with `needs` or `fails` cannot be stored in a value | `App` service with routes as data (proven) |
| `@derive(std.Json)` refuses recursive types | boxed wrapper with a hand-written codec (proven) |
| Derived unions fail on unknown tags | generator emits an `Unknown` variant |
| No multipart request builder found in `pkg/http` | write one in phase 2 |
| No default TLS or crypto backend | the app provides `tls.awslc`; examples show the exact lines |
| Users must grant capabilities to dependencies by hand | document the exact `Dep` and `Grant` block |
| No central package registry | publish through GitHub tags |
| No dynamic import | smart plugins become compile-time registration |
| No MongoDB package | skip Mongo storage at first; the `Storage` service lets others add it |
| The VM is too slow for 2048-bit maths (over 30 s) | small vectors on the desktop, full size in CI |
| Native Windows builds need Clang and the MSVC tools | build on GitHub Actions |
| Pre-alpha: no compatibility before 1.0, crypto and TLS unaudited | pin the version; warn users |
