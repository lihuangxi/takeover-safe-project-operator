# Bootstrap State

Use this subflow when the project does not yet have a takeover-safe state layer.

## Trigger Conditions

Run `bootstrap-state` when any of these are true:

- `AGENTS.md` is missing
- `docs/ai-collaboration/` does not exist
- `.agent-state/current.yaml` is missing
- the project has only broad notes, PRDs, or chat summaries
- the user asks what to do next but no current-state system exists

## Goal

Create the smallest useful operating state so future work can proceed safely without relying on chat history.

## Preferred Output Set

Create these files first:

1. `AGENTS.md`
2. `docs/ai-collaboration/CURRENT.md`
3. `docs/ai-collaboration/TASK_BOARD.md`
4. `docs/ai-collaboration/CHANGELOG.md`
5. `docs/ai-collaboration/ACCEPTANCE.md`
6. `docs/ai-collaboration/QUALITY_GATES.md`
7. `docs/ai-collaboration/VERIFICATION.md`
8. `docs/ai-collaboration/HANDOFF_LEDGER.md`
9. `docs/ai-collaboration/roles/orchestrator.md`
10. `docs/ai-collaboration/roles/builder.md`
11. `docs/ai-collaboration/roles/qa.md`
12. `.agent-state/current.yaml`

## Fill Order

Fill in this order:

1. `AGENTS.md`
2. `CURRENT.md`
3. `TASK_BOARD.md`
4. `ACCEPTANCE.md`
5. `QUALITY_GATES.md`
6. `VERIFICATION.md`
7. `HANDOFF_LEDGER.md`
8. role files
9. machine state

## Writing Rules

- write current truth, not full project history
- keep placeholders explicit when the answer is unknown
- never pretend acceptance or verification already exist
- seed the default quality gates even if command details are still placeholders
- mark high-risk review boundaries explicitly when known
- keep one active task only

## Deterministic Scaffold

When the user wants fast initialization or the file set is entirely absent, run:

```text
py scripts/scaffold_bootstrap_state.py --repo-root <project-root>
```

Use `--replace-existing` only when the user explicitly wants to overwrite placeholder state files.

## Stop Conditions

Do not dispatch more AI work yet if:

- current objective is missing
- non-goals are missing
- task board has no owner per task
- code-changing work has no quality gate definition
- a known high-risk task has no human-review owner
- machine state has no active role and task

## Completion Check

The bootstrap is complete when a fresh AI can answer:

- what are we building now
- what is out of scope
- what is the current task
- who owns it
- which quality gates must pass
- what evidence to collect
- what is the next step
