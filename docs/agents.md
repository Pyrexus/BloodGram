# Rules for agents

## Start here

1. Read "CURRENT STATE" in [timeline.md](timeline.md), then [plan.md](plan.md) and [architecture.md](architecture.md).
2. Do only the work named there. Phase 1 starts only after the owner approves.

## Rules for everyone

- Telegram's official docs win over any other source.
- **Clean room:** aiogram (MIT) and Kurigram (LGPL-3.0) may be read for features and behaviour. Never copy or translate their code, docs or error tables. Do not use the tdesktop schema (GPL).
- Never write tokens, API hashes, phone numbers, session strings or personal details to any file, log or commit. Live tests read secrets from the environment.
- Never edit a generated file by hand. Change the generator.
- Every security check in Telegram's guidelines needs a test proving that bad input is rejected.
- Do not weaken or skip a test to make it pass. Report the failure.
- Reuse `std` and Blood's packages before writing a helper (`blood pkg search`).
- Pin Blood 0.0.28. Only the lead upgrades it.
- Desktop: `blood check` and targeted `--engine vm` tests only. Heavy work goes to GitHub Actions.

## Roles

A single agent may hold several roles. Sub-agents are started only if the owner agrees.

| Role | Owns |
|---|---|
| Lead | `docs/`, `package.blood`, `workspace.blood`, `.github/`, merges, `timeline.md` |
| Generator | `tools/gen/`, `schema/`, all generated files |
| Bot | `src/bot/`, `src/types/` helpers |
| Framework | `src/app/`, `src/fsm/`, `src/text/`, `src/utils/`, `ext/storage_*` |
| MTProto | `src/tl/` runtime, `src/crypto/`, `src/mtproto/`, `ext/crypto_awslc/` |
| Client | `src/client/` |
| Test and review | `src/testing/`, `examples/`, reviews of every branch |

Changing another role's file needs the lead's agreement.

## Branches and commits

- `main` stays green. Work on `phaseN/topic` branches; the lead merges.
- Commit format: `area: what changed`, one topic per commit.
- Commit with the repo-local GitHub noreply address, as the owner alone. Never add a `Co-Authored-By` line, a "Generated with" line or any other mention of an AI tool to commits, pull requests or releases.
- No force pushes to `main`.
- `experiments/phase0` is an isolated record and is never merged.

## Review and handover

1. The author runs the check, lint and targeted tests, then pushes.
2. CI must pass.
3. The reviewer checks the work against the official docs, the security rules and the clean-room rule.
4. The author reports to the lead: files changed, tests and results, open problems, next step.
5. The lead merges, updates `parity.md` and `timeline.md`, and records the commit hash.

Only the lead writes `timeline.md`. Log the intent before an action and the result after it.
