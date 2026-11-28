# tools — Small scripts

← [Home](../README.md)

Status: **filled 2026-11-28** (migration). Who decides: Claude maintains; any paid tool needs approval.

| Path | Content |
|---|---|
| [logo/](logo/README.md) | Rebuilds the logo files of `01-brand/logo/` from their sources |
| [check-docs.py](check-docs.py) | Vault check: broken links, wikilinks, conflict markers, secrets, statuses, MEMORY.md length, VALIDATED decisions changed on main. `python3 tools/check-docs.py` (whole vault) or `--changed` |
| [hooks/](hooks/) | Claude Code hooks (declared in `.claude/settings.json`): [session_start.py](hooks/session_start.py) (freshness of this copy, open PRs), [protect_b.py](hooks/protect_b.py) (no category B edits on main), [stop_check.py](hooks/stop_check.py) (runs the check on changed files before Claude finishes) |

FUTURE: image export (web / social sizes) and a duplicate check (SHA-256 + perceptual hash) for the registry
([04-creation/REGISTRY.md](../04-creation/REGISTRY.md)). Guard-rails, not absolute guarantees.
