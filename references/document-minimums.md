# Document Minimums

These are the minimum files expected by this skill.

## Required Shared Files

### `AGENTS.md`

Purpose:

- top-level project entrypoint
- read order
- repo map
- core rules

Must answer:

- where project state lives
- which files are canonical
- where quality gates live
- which actions require human review
- where logs, traces, and screenshots should be captured
- which actions require caution

### `docs/ai-collaboration/CURRENT.md`

Purpose:

- current phase
- current objective
- explicit non-goals
- top blocker

Must stay short.

### `docs/ai-collaboration/TASK_BOARD.md`

Purpose:

- visible task state

Expected columns:

- task
- owner
- status
- risk
- required gates
- dependency
- evidence
- cleanup follow-up
- done when

Recommended statuses:

- `ready`
- `in_progress`
- `review`
- `verified`
- `done`
- `blocked`

### `docs/ai-collaboration/CHANGELOG.md`

Purpose:

- append-only record of meaningful project changes

Do not use this as a task board.

### `docs/ai-collaboration/ACCEPTANCE.md`

Purpose:

- project-specific acceptance conditions

Must answer:

- what counts as good enough now
- which checks are human-only
- which checks are automated
- which risks block release or sign-off

### `docs/ai-collaboration/QUALITY_GATES.md`

Purpose:

- default quality gates
- risk-tier rules
- human review triggers
- observability evidence sources
- cleanup follow-up rules

Must answer:

- which gates are mandatory for code-changing work
- which gates apply by risk tier
- when human review is mandatory
- where evidence should be captured from
- how repeated AI slop becomes follow-up work

### `docs/ai-collaboration/VERIFICATION.md`

Purpose:

- evidence that a task was checked

Each entry should include:

- method or command
- scope
- evidence path or artifact
- result
- remaining gaps

### `docs/ai-collaboration/HANDOFF_LEDGER.md`

Purpose:

- session-level handoff entries

Each entry must include:

- role
- objective
- what changed
- current truth
- risk level
- required gates
- blocker
- files in play
- exact next step

## Required Role Files

At minimum:

- `roles/orchestrator.md`
- `roles/builder.md`
- `roles/qa.md`

Each role file must contain:

- current status
- active task
- owned scope
- risk level
- required gates
- evidence to collect
- files in play
- blockers
- exact next step

## Machine State

### `.agent-state/current.yaml`

Purpose:

- machine-readable snapshot for quick recovery

Recommended fields:

```yaml
phase: intake|planning|implementation|verification|takeover
objective: ""
active_role: ""
active_task: ""
status: ready|in_progress|review|verified|done|blocked
top_blocker: ""
risk_level: low|medium|high|critical
required_gates: []
human_review_required: false
evidence_paths: []
cleanup_followups: []
next_step: ""
last_updated: ""
```

## Minimum Creation Rule

If these files do not exist:

1. do not pretend the project is fully initialized
2. recommend creating the smallest viable subset first
3. delay multi-role dispatch until the minimum state system exists

Preferred deterministic scaffold:

```text
py scripts/scaffold_bootstrap_state.py --repo-root <project-root>
```

## Freshness Check

Treat the state as stale if:

- CURRENT and TASK_BOARD disagree on the active task
- a task is `done` but no verification exists
- a task is `verified` but ACCEPTANCE has no matching check
- a high-risk task has no named reviewer or human-review rule
- VERIFICATION has no evidence for a bug or regression task
- HANDOFF_LEDGER is older than the latest meaningful code change
- role files do not match the active task board
