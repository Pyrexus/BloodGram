# BloodGram plan

Status: approved by the owner on 2026-12-31 and being built. Progress is in [timeline.md](timeline.md).

## Goals

- A Telegram library written in Blood, imported as `bloodgram`.
- The Bot API side matches aiogram; the MTProto Client API side matches Kurigram.
- Telegram's official documentation decides correct behaviour. aiogram and Kurigram are feature references only.

## Scope

In scope: everything listed in [parity.md](parity.md), examples, user docs and tagged GitHub releases.

Out of scope for 1.0: voice and video call media, secret chats (Kurigram has neither), a graphical client, and any feature that breaks Telegram's API terms (for example ghost mode or bulk spam tools).

## Phases

Estimates are agent working time, including CI waits. They are rough and exclude waiting for the owner or for fixes in Blood itself.

| # | Phase | Main tasks | Depends on | Done when | Estimate |
|---|---|---|---|---|---|
| 0 | Planning | research, experiments, these docs | none | owner approves | done |
| 1 | Foundation | package skeleton, CI, error types, logging, code generator for both schemas, drift check | 0 | generated types compile; CI is green | 1 to 2 h |
| 2 | Bot API | types, methods, unions, HTTP client, multipart upload, downloads, typed errors, retry | 1 | every 10.5 method encodes and decodes in tests; a live test bot replies | 2 to 3 h |
| 3 | Bot framework | routers, filters, middleware, FSM, scenes, storages, polling, webhook, formatting, keyboards, i18n, test kit | 2 | the example bots pass on the mock server and live | 3 to 5 h |
| 4 | MTProto core | TL runtime, transports, proxies, AES-IGE/CTR, RSA_PAD, DH, auth key, encryption, salts, acks, containers, RPC errors | 1 | `help.getConfig` works on a Telegram test DC | 3 to 5 h |
| 5 | Client | login (phone, 2FA, QR, bot), sessions, DC migration, peers, updates with gap recovery, handlers, MTProxy | 4, 3 | a test account logs in, resumes and receives updates | 3 to 5 h |
| 6 | High-level client methods | the 476 Kurigram methods, files, CDN, media groups, file_id | 5 | every row in parity.md is done, or skipped with a reason | 6 to 10 h |
| 7 | Hardening and release | fuzzing, soak test, security review, docs, examples, v0.1.0 tag | 2 to 6 | a clean project can install and run the tagged release | 3 to 4 h, plus a 24 h soak test |

Total: about 21 to 34 hours of agent time. Phases 2 to 3 and phase 4 can run in parallel. A usable bot library exists after phase 3.

## Test strategy

**On the desktop** (2 cores, 12 GB RAM, no Clang): `blood check` and `blood test --engine vm -k NAME` on the file being changed. Each run took 2 to 8 seconds in the experiments. No native builds and no full-suite runs here.

**On GitHub Actions** (Linux x64 first, then Windows and macOS):
- all tests, native and release builds, crypto benchmarks and 2048-bit vectors
- code generation, with a check that committed output is up to date
- mock Bot API server and mock MTProto server tests
- fuzzing of the JSON, TL and transport decoders
- live tests, started manually, with secrets held in GitHub Actions and never run for forks

Crypto tests use published vectors plus values computed with OpenSSL and Python.

## Risks

| Risk | Impact | Plan |
|---|---|---|
| Blood is pre-alpha with near-daily releases and no compatibility promise | breakage | pin 0.0.28; upgrade in a dedicated commit using `blood rewrite` |
| Blood crypto and TLS are unaudited | security | AWS-LC for TLS; optional AWS-LC backend for MTProto; warn users in the README |
| Pure-Blood AES is not constant time | key leakage on shared machines | document it; recommend the native backend for user accounts |
| Compile time of about 2,700 TL definitions | slow builds | type check measured in research.md; native build time is still unknown, so measure it early in phase 1 and split by group |
| No multipart request builder in `pkg/http` | blocks uploads | write a small one in phase 2; check streaming for large files |
| Handlers cannot be stored as closures | API differs from aiogram | `App` service design in architecture.md |
| Telegram may limit accounts that use unofficial clients | account loss | use test DCs first and a spare account, never a main one |
| Copying LGPL code by accident | licence problem | clean-room rule in agents.md |
| Windows support in Blood is experimental | platform bugs | Linux is the reference platform |

## Open questions for the owner

1. Licence for BloodGram: MIT is recommended.
2. Is the `App` service style acceptable, given that Blood refuses aiogram-style stored handlers?
3. May an optional native (C, AWS-LC) crypto package exist beside the pure-Blood default? HTTPS needs AWS-LC in any case.
4. Can you supply a test bot token and a spare account's `api_id` as GitHub Actions secrets when phases 2 and 5 start?
5. Bot side first (recommended), or bot and client in parallel?
6. Is `Pyrexus` the right GitHub account for the repo?
