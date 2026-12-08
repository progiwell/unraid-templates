# AGENTS.md — `progiwell/unraid-templates`

Repository guide for AI coding agents maintaining Progiwell's Unraid Community Applications XML templates.

## Directory Layout

- `ca_profile.xml` — Root maintainer profile required by `ca.unraid.net`.
- `templates/*.xml` — Unraid DockerMan v2 container templates (one XML file per container).
- `tests/test_templates.py` — XML schema, attribute, security-mask, and OpSec unit tests.
- `VERSION` — Repository semantic version.
- `.github/workflows/` — CI (`tests.yml`) and automated PR review (`pr_council.yml`).

## Template Conventions

- Keep `<Config ...>` attributes clean on a single line without manual spacing quirks.
- Always mark secrets (`API_AUTH_KEY`, `RD_API_KEY`, etc.) with `Mask="true"`.
- Default Unraid host ownership to `PUID=99`, `PGID=100`, `UMASK=002`, and TRaSH-aligned `/mnt/user/data/downloads`.
- Target host phrasing at `"NAS, home server, or local machine"`, omit claims about advertising, and never include personal handles, internal IPs, or local user paths.

## Build, Lint & Test

```bash
python3 -m unittest discover -s tests -v
ruff check tests/
```

Use isolated worktrees under `.worktrees/issue-<N>` with `GH_CONFIG_DIR="$HOME/.config/gh-progiwell"` for all PRs.
