# Fork workflow

This fork (`GenNetEng/Spirit-PTCGO`) tracks upstream (`Bratah123/Spirit-PTCGO`) and carries a few changes of its own. This file lives only on `gennet/main`. It never goes upstream.

## Remotes
- `origin`: `GenNetEng/Spirit-PTCGO` (this fork).
- `upstream`: `Bratah123/Spirit-PTCGO`.
- `gh` defaults to the upstream parent. Always pass `--repo GenNetEng/Spirit-PTCGO` when opening or merging PRs inside the fork, or use `--repo Bratah123/Spirit-PTCGO` on purpose to send one upstream.

## Branches
| Branch | Holds | Who changes it |
|---|---|---|
| `main` | Upstream `main` plus changes going upstream. Source of every upstream PR. | PR only. |
| `gennet/main` | Everything in `main` plus fork-only changes. Tags go here. | PR only. |
| feature branches | One change each. Short-lived, deleted after merge. | The author. |

Rules for both long-lived branches: no direct pushes, no force pushes, merge only after the owner approves that merge.

## Pattern A: change going upstream
Code fixes, new routes, tests.
1. Sync first: `git fetch upstream`, then update `main` from `upstream/main` (fast-forward only).
2. Branch off `main`: `git checkout -b feat/<slug> main`. The change must stand alone and include its tests. Keep it free of fork-only files (like this one).
3. MR 1: PR `feat/<slug>` into `main` (fork), reviewed and merged on approval.
4. MR 2: bring that into `gennet/main`. Merge `main` into a branch off `gennet/main` named `sync/<slug>`, then PR `sync/<slug>` into `gennet/main`. Do not cherry-pick unless the commit is self-contained.
5. Send upstream: open a PR from `GenNetEng:main` to `Bratah123:main` (`gh pr create --repo Bratah123/Spirit-PTCGO --base main --head GenNetEng:main`). It carries every commit on fork `main` that upstream lacks, so `main` may only ever hold changes meant for upstream. If upstream declines a change, revert it on `main` (PR), and it stays in `gennet/main`.

## Pattern B: change only for this fork
Docs, launcher-specific routes upstream rejected, fork notes, CI tweaks.
1. Branch off `gennet/main`: `git checkout -b fork/<slug> gennet/main`.
2. One PR into `gennet/main`. Never into `main`.
3. These commits must never reach `main` or an upstream PR. If a fork-only branch later becomes upstreamable, re-create it from `main` (or cherry-pick self-contained commits).

## Keeping in sync
- Upstream to `main`: fast-forward after each `git fetch upstream`.
- `main` to `gennet/main`: PR from `sync/main-<date>` (a branch off `gennet/main` with `main` merged in). Resolve conflicts on that branch, not on `gennet/main`.

## Tags and changelog
- Tag on `gennet/main` only, after a merge the owner approved: `gennet-v<MAJOR>.<MINOR>.<PATCH>`, annotated, never pushed upstream.
- The tag name stays plain. The tag message records the upstream base: `upstream Bratah123/Spirit-PTCGO@<sha>, client <version>`, plus a one-line note of what changed since the last tag.
- `CHANGELOG.md` (fork-only, Keep a Changelog) lists fork changes under `[Unreleased]` as PRs merge. At tagging, rename `[Unreleased]` to the tag and date, and add its `Upstream base:` line.
- Every upstream sync adds an `Upstream sync` entry: `old..new` shas, commit count, notable items (client version, routes, config, schema, anything touching files this fork changed), and conflicts resolved. Upstream has no tags, so shas are the version.
- Work PRs add their line to `[Unreleased]`; the tag PR does the rename.

## Commit and PR conventions
- Match upstream's prefix style in commit subjects (`FIX:`, `REFACT:`, `DOCS:`) and use its PR template (`.github/pull_request_template.md`).
- `docs/` is gitignored upstream. Fork-only docs use `git add -f` or live at the repository root, like this file.
- Stage files by name. Never amend published commits.
