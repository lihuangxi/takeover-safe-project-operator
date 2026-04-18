# High-Risk Prompt Templates

Use these templates when a common high-risk slice needs a copyable prompt fast.
They are designed to work with `$takeover-safe-project-operator`, not to bypass it.

## How To Use

1. Pick the closest template.
2. Replace the bracketed placeholders with project truth.
3. Keep the risk level, quality gates, and evidence lines explicit.
4. If the template does not fit, fall back to `operator-mode` plus `change-scoped-hardening`.

## Available Templates

### Authentication or Authorization Change

File:

- `assets/prompts/auth-change-prompt.txt`

Use when:

- login or session logic changes
- permission boundaries change
- role or policy checks change

### Database Change

File:

- `assets/prompts/database-change-prompt.txt`

Use when:

- schema or migration files change
- query shape changes with data-risk implications
- backfill, rollback, or compatibility concerns exist

### Dependency Upgrade

File:

- `assets/prompts/dependency-upgrade-prompt.txt`

Use when:

- framework, SDK, runtime, or lockfile updates change behavior
- a security or compatibility upgrade has meaningful blast radius

### Production Bugfix

File:

- `assets/prompts/production-bugfix-prompt.txt`

Use when:

- there is a live incident, release blocker, or regression in a user-facing flow
- logs, traces, screenshots, or failing commands already exist or must be collected first

## Template Quality Rules

Each template should preserve:

- explicit role
- read order
- owned task
- risk level
- required quality gates
- evidence to collect
- what not to touch
- a short restatement before acting
