---
paths:
  - "src/**"
  - "tests/**"
  - "dashboard/**"
  - ".claude/hooks/**"
  - ".claude/skills/**"
  - ".githooks/**"
  - ".github/**"
  - "justfile"
  - "pyproject.toml"
  - "uv.lock"
---

# Development mode

You are working on the repo's code, schemas, skills, hooks, tests or CI.
Before changing anything here, read `docs/development.md` (the rules for
development mode) if you haven't this session. The short version:

- The LinkML schemas in `src/cap_tracking/schemas/` are the only place a
  field, an allowed value or a rule is defined. Never edit
  `src/cap_tracking/generated/` or a `<!-- BEGIN GENERATED -->` block by
  hand, and never retype a list of allowed values: import it from
  `cap_tracking.generated.vocab`. After changing a schema, run
  `just generate`.
- Tests never write into `data/`.
- Before committing: `just generate` (if a schema changed), `just check`,
  `uv run pytest -q`.
