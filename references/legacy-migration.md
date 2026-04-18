# Legacy Migration

Use this subflow when the repository already has useful project documents, but they are not structured as a takeover-safe operating layer.

## Trigger Conditions

Run `legacy-migration` when any of these are true:

- there is a large mainline or status document
- there are planning docs but no distinct CURRENT/TASK/ACCEPTANCE split
- role or progress information exists only in bespoke files
- the user says the old project already has docs and wants to continue without starting over

## Goal

Preserve existing project knowledge while moving daily operating state into the takeover-safe layout.

## Inventory First

List the legacy files before migrating. For each file, classify it as:

- `current-truth`
- `historical-source`
- `replace`

## Common Mapping Heuristics

- old mainline/status doc -> `CURRENT.md` + `CHANGELOG.md`
- old task dispatch / milestone file -> `TASK_BOARD.md`
- old acceptance / delivery docs -> `ACCEPTANCE.md` + `VERIFICATION.md`
- old CI rules / quality checklists / risk docs -> `QUALITY_GATES.md`
- old role notes -> `roles/*.md`
- old directory guide / operating rules -> `AGENTS.md`

## Migration Rules

- migrate only the current truth that matters for the next work slice
- do not copy full history into CURRENT
- keep append-only history in CHANGELOG or HANDOFF_LEDGER
- if two old docs disagree, log the mismatch instead of silently choosing
- keep old docs as reference until the new layer proves stable

## Conflict Handling

If legacy docs disagree on the current phase, active task, or done state:

1. stop dispatching new work
2. log the conflict in the new state layer
3. recommend a repair step before more implementation

## Completion Check

Migration is complete when:

- CURRENT contains only current truth
- TASK_BOARD has one owner per task
- ACCEPTANCE and VERIFICATION are distinct
- QUALITY_GATES defines the active risk and verification rules
- role files exist for the active roles
- machine state points to one active role and one active task
- legacy docs are no longer the only source needed for safe continuation
