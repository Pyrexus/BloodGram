# BloodGram timeline

## CURRENT STATE

- **Phase:** 0, planning (no library code allowed until the owner approves)
- **Work in progress:** repo setup, then research
- **Active sub-agents:** none (lead agent working alone)
- **Blockers:** none
- **Last commit:** none yet
- **Exact next step:** initialise git, create the public GitHub repo, push this file, then read the Blood docs

## LOG

Times are IST (UTC+05:30). An entry is written as PLANNED before the action and its result is filled in after.
A commit cannot contain its own hash, so hashes are filled in by the following commit.

| ID | Date and time | Agent | Action | Path | Reason | Result | Commit |
|---|---|---|---|---|---|---|---|
| T001 | 2026-12-31 15:38 | lead | create | docs/timeline.md | The brief requires the timeline before anything else | done | pending |
| T002 | 2026-12-31 15:38 | lead | git init, create public repo, push | GitHub: BloodGram | The brief asks for a public repo with docs pushed as we go | PLANNED | pending |
| T003 | 2026-12-31 15:45 | lead | decision | git config (repo-local) | Commits are public; use the GitHub noreply address so no private email is published | done | pending |
| T004 | 2026-12-31 15:45 | lead | clone references | ../_bloodgram-lab/src (outside the repo) | Study Blood, aiogram and Kurigram; experiments stay isolated from the repo | in progress; the shallow clone passed 400 s and moved to the background | n/a |
