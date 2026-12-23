# Changelog (fork only)

Changes carried by `GenNetEng/Spirit-PTCGO` on `gennet/main`, in [Keep a Changelog](https://keepachangelog.com/) style. This file never goes upstream. Upstream has no tags or releases, so every release records the upstream commit it is based on, and every upstream sync gets its own entry.

Release tags: `gennet-vMAJOR.MINOR.PATCH` on `gennet/main`. See `FORK_WORKFLOW.md`.

## [Unreleased]

### Fixed
- V-UNION pieces share one 4-copy limit by card name, not one per piece (rulebook Appendix 11). Saved decks with more than 4 of one V-UNION are now flagged `MaxDuplicates`. Also an upstream candidate (#17).

## [gennet-v0.1.0] - 2026-12-18
- Upstream base: `Bratah123/Spirit-PTCGO@633f5e0` ("V-UNIONs list all their attacks in the overflow list (#307)"), game client 2.95.0.5815.

### Added
- `FORK_WORKFLOW.md`: branching, upstream PR and tagging rules for this fork.
- `docs/analysis/`: HTTP API reference and architecture and security notes, read-only analysis for launcher integration.
- `CHANGELOG.md`.

### Upstream sync
- none (initial fork point).

<!--
Entry template for a later sync:
### Upstream sync (YYYY-MM-DD)
- `Bratah123/Spirit-PTCGO@<old>..<new>`: N commits. Notable: <one line each for client version, routes, config, DB schema, or anything touching a file this fork changed>.
- Conflicts resolved: <none, or files and how>.
-->
