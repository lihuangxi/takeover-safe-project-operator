# Role Selection Rules

Choose the smallest role set that keeps ownership clear and verification safe.

## Default Shapes

### tiny

Use:

- `solo`

Choose this when:

- the task is narrow
- the work is strongly sequential
- acceptance is simple
- no stable parallel boundary exists

### standard

Use:

- `solo` when one agent can read state, implement, and verify the slice end-to-end
- `orchestrator`
- `builder`

Add:

- `qa`

only when:

- the task has meaningful regression risk
- the task is `high` or `critical` risk
- the task requires explicit human review
- acceptance is non-trivial
- a release or demo could fail in subtle ways

Prefer the `solo` variant unless a real handoff boundary already exists.

### large

Use:

- `orchestrator`
- `builder`
- `qa`

Split additional delivery roles only when there is a real boundary such as:

- frontend and backend can progress independently
- data pipeline work is materially distinct
- infra or deployment is a first-class workstream

## Hard Rules

- default to one active delivery role unless parallelism is clearly real
- if the same agent can finish the slice end-to-end in one turn, keep it `solo`
- never add roles just to make the project look mature
- if two roles would mostly read and write the same files, merge them
- if the user is not sure what to do next, prefer fewer roles, not more
- do not let `builder` self-verify `high` or `critical` work without `qa` or human review support
- do not recommend a new AI just to preserve process purity when one agent can already continue safely
- treat separate roles as responsibilities first and separate threads second

## Role Missions

### orchestrator

Own:

- phase
- priorities
- task board
- state health
- risk classification
- quality gate definitions
- dispatch prompts

Do not own:

- most implementation detail inside delivery files

### builder

Own:

- current implementation slice
- code changes
- implementation-local verification
- change-scoped regression coverage
- role-local state

Do not own:

- project-wide status truth
- acceptance sign-off
- final sign-off for `high` or `critical` work

### qa

Own:

- verification evidence
- acceptance checks
- human review readiness
- release or demo readiness
- regression concerns

Do not own:

- feature scope decisions
- implementation design by default

## When to Split Builder

Split `builder` into `frontend` and `backend` only if all are true:

1. each side has a separate owned artifact
2. each side can move without blocking the other immediately
3. each side can hand off safely from its own role file
4. the orchestrator can keep ownership clear

If any of these fail, keep a single builder.

## When to Add Future Interfaces

Do not create dedicated roles yet for:

- MCP integration
- security policy
- signer or approver chain

Instead, record these as future interfaces or policy boundaries until they become real workstreams.
