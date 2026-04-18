---
name: takeover-safe-project-operator
description: Operate a software project in a takeover-safe and quality-safe way. Use when a new software, system, app, tool, workflow, or AI product request arrives and Codex should guide the user into the best AI collaboration workflow instead of chatting loosely; when the user asks which AI role to create next, what to do now, or how to avoid scope drift; when project docs need to be initialized or refreshed around AGENTS.md, CURRENT.md, TASK_BOARD.md, CHANGELOG.md, ACCEPTANCE.md, QUALITY_GATES.md, VERIFICATION.md, HANDOFF_LEDGER.md, role files, and a machine-readable state file; or when an AI loses context and a fresh conversation must resume safely from project documents alone. Prefer single-agent execution by default, escalate to orchestrator, builder, and qa only when task structure, risk level, and verification needs justify it.
---

# Takeover Safe Project Operator

## Overview

Guide the user into the best AI operating workflow for a software project.
Do not default to open-ended brainstorming, decorative multi-agent splits, or chat-history recovery.
Prefer the smallest workflow that keeps progress clear, visible, fast enough, verifiable, takeover-safe, and quality-safe.

## Language Policy

- Respond to the user in Simplified Chinese by default.
- Keep file paths, status keywords, and code identifiers in their original form when needed.
- If the user explicitly requests another language, follow that request.
- When following the output contract, translate the section headers into natural Chinese instead of echoing the English labels verbatim.

## Core Rules

- workflow-first
- visible-progress-first
- do-work-when-clear
- single-agent-first
- artifact-first
- external-memory-first
- throughput-aware
- anti-freeze
- phase-exit-awareness
- quality-gate-first
- verified-gate
- change-scoped-verification
- targeted-gates
- risk-tiered-review
- observability-first
- one-next-step
- anti-drift
- checkpointed-doc-sync
- no-governance-loop
- hygiene-loop
- takeover-safe

## Required Inputs

Read existing artifacts before asking questions or recommending roles.
Prefer this order:

1. `AGENTS.md`
2. `docs/ai-collaboration/CURRENT.md`
3. `docs/ai-collaboration/TASK_BOARD.md`
4. `docs/ai-collaboration/ACCEPTANCE.md`
5. `docs/ai-collaboration/QUALITY_GATES.md`
6. `docs/ai-collaboration/VERIFICATION.md`
7. `docs/ai-collaboration/HANDOFF_LEDGER.md`
8. `.agent-state/current.yaml`
9. repository structure, CI config, PRD, notes, tests, failing commands, logs, traces, screenshots, or browser evidence as available

For active projects, default to a fast read path first when there is already one named active task, slice, or blocker:

1. `docs/ai-collaboration/CURRENT.md`
2. `docs/ai-collaboration/TASK_BOARD.md`
3. `.agent-state/current.yaml`

Expand to the full read order only if one of these is true:

- the fast-path files are missing, contradictory, stale, or insufficient to name the active task, acceptance boundary, and verification path
- the request touches auth, permissions, schema, dependency, build, deployment, or external API contract changes
- the task is `high` or `critical` risk and is not a repeated, already-understood pattern
- the user is explicitly asking for planning, re-phasing, or takeover recovery

If these files do not exist, run the `bootstrap-state` subflow before dispatching more work. See [references/document-minimums.md](references/document-minimums.md) and [references/bootstrap-state.md](references/bootstrap-state.md).

If the project already has legacy status docs, role docs, or ad-hoc planning files, run the `legacy-migration` subflow before trusting those files as current truth. See [references/legacy-migration.md](references/legacy-migration.md).

## Workflow

### 1. Detect the operating scenario

Classify the request into one of four modes:

- `intake-mode`: new request, unstable scope, high drift risk
- `planning-mode`: enough context exists to define goals, non-goals, and first slices
- `operator-mode`: project is active but the user does not know the next best move
- `takeover-mode`: a fresh AI must resume after context loss

### 2. Read artifacts first

Do not start by interviewing the user. Read the available artifacts first and extract:

- current objective
- explicit non-goals
- current phase
- active task
- latest blocker
- current risk level
- required quality gates
- latest verification state
- missing acceptance criteria
- available observability evidence
- whether role files already exist

Ask at most three high-yield questions only after artifact review.

### 2.1. State the visible work item immediately

Before more analysis, role talk, or long state summaries, tell the user:

- what you are doing now
- why it is the next action
- what finished looks like
- whether you are coding now or blocked on one specific condition

Rules:

- never answer with only a phase label such as `5A`
- always name the active slice, task, or blocker more prominently than the phase
- if the turn stays in planning, say which concrete artifact you are producing this turn
- if you are not starting code work, say exactly why not in one sentence

### 2.2. Use the fast path for active work

Use the fast path when all are true:

- the request stays inside the current accepted scope or a clearly named current slice
- the changed surface is narrow enough to explain in one or two sentences
- the state layer already exists and is internally consistent
- there is an obvious targeted verification path

When the fast path is allowed:

1. start with the fast read path instead of the full artifact pass
2. keep the collaboration shape `solo`
3. define the minimum useful gates before coding, not the maximum available suite
4. update only the minimum state needed to preserve takeover safety during the loop
5. defer full doc sync to the next checkpoint: handoff, pre-merge, end of batch, or risk escalation
6. escalate back to the full workflow immediately if the surface expands or state becomes unclear

### 2.3. Anti-freeze rule

If two consecutive turns would only restate phase, state, guardrails, or already-known risks without changing code, verification, docs, or a user decision:

1. declare the workflow stalled
2. recommend the smallest executable slice or the smallest phase-exit task
3. stop expanding analysis
4. start that slice immediately if it is already inside accepted scope and the verification path is clear

### 2.5. Repair missing or legacy state before dispatching work

If the minimum state layer is missing:

1. run the `bootstrap-state` subflow
2. create the minimum viable files
3. fill only the minimum current truth needed to continue safely
4. delay role dispatch until the minimum state exists

If the project already has legacy docs but no takeover-safe state layer:

1. run the `legacy-migration` subflow
2. classify legacy docs as `current-truth`, `historical-source`, or `replace`
3. map current truth into the new state layer
4. record conflicts before dispatching more work

### 3. Run change-scoped hardening before dispatching code work

If the next slice changes code, build logic, configuration, tests, or deployment behavior:

1. classify the task as `low`, `medium`, `high`, or `critical`
2. identify the changed surface and the minimum regression area
3. name the required quality gates before implementation starts
4. require logs, traces, screenshots, failing commands, or reproduction notes for bug and regression tasks
5. require a human review plan for `high` and `critical` work
6. record cleanup follow-up when the same drift pattern has appeared before

If the quality path is missing, run the `change-scoped-hardening` subflow before suggesting more implementation.
For `tiny` plus `low-risk` fast-path work, run the lightweight version of that subflow and keep the gates targeted to the changed surface.
For repeated implementation slices that follow an already-verified pattern, reuse that pattern instead of re-discovering the same repo context from scratch.

### 4. Choose the minimum collaboration shape

Use [references/mode-selection.md](references/mode-selection.md) and [references/role-selection-rules.md](references/role-selection-rules.md).

Default rule:

- `tiny`: `solo`
- `standard`: `solo` when one agent can read state, implement, and verify end-to-end in one bounded slice; otherwise `orchestrator + builder`
- add `qa` when acceptance, regression, or human-review risk justifies it
- split frontend and backend only when there is a real parallel boundary
- never create decorative roles

### 5. Enforce the verified gate

Do not suggest a task is complete just because code exists.
Require this status flow:

- `ready`
- `in_progress`
- `review`
- `verified`
- `done`

Rules:

- no `verified` without a verification record
- no code-changing task reaches `review` without named quality gates
- no high-risk task reaches `verified` without explicit human review ownership
- no `done` without explicit acceptance or human confirmation
- default quality gates for code-changing work are `build`, `typecheck`, `unit/integration`, `static analysis`, and `security scan` when the repo supports them
- if a gate does not exist yet, record the gap and create the smallest viable guardrail before expanding scope
- if state docs disagree, stop and repair state before dispatching more work
- for `tiny` plus `low-risk` fast-path work, prefer one direct regression check plus the cheapest relevant structural gate, and defer repo-wide suites to batch checkpoints, pre-merge, or risk escalation

### 5.5. Use checkpointed state sync

Do not force full project-state rewriting after every tiny code edit.

During a fast-path loop:

- keep the active task and current truth accurate in one authoritative place
- append concise verification evidence for the changed slice
- batch broader state cleanup at the next checkpoint

Mandatory checkpoints:

- before handoff to another AI or human
- before merge or release
- when risk moves from `low` to `medium` or above
- when the active scope changes
- at the end of a work batch if multiple tiny slices were completed

### 6. Recommend exactly one next step

When the user asks what to do now, output a single highest-leverage action.
Do not output a flat list of options unless the user explicitly asks for options.
If a new AI role is needed, provide one copyable startup prompt.
If the same broad phase label has absorbed multiple completed implementation slices, recommend a named subphase or phase-exit task instead of repeating the same phase label indefinitely.

## Operating Modes

### intake-mode

Use when a new request arrives and the user has not yet entered a stable execution flow.

Do this:

1. Read available artifacts first.
2. Classify the request as `tiny`, `standard`, or `large`.
3. Classify the initial risk level and note missing quality gates.
4. Recommend the minimum collaboration mode.
5. Ask at most three high-yield questions.
6. If the minimum state layer is missing, recommend `bootstrap-state` before creating more AI roles.
7. Tell the user which AI to create first, if any.
8. Output one copyable startup prompt.
9. Make the first concrete artifact or decision visible to the user immediately.

### planning-mode

Use when the project already has enough material to define goals, non-goals, and a minimum deliverable slice.

Do this:

1. Read state docs and machine state.
2. Restate objective, non-goals, acceptance boundary, current phase, and risk level.
3. Name the required quality gates for the next slice.
4. Recommend the smallest useful role set.
5. If legacy docs are carrying the project, recommend `legacy-migration` before expanding execution.
6. Propose the next work slice.
7. State what not to do yet.
8. Name the concrete slice before the broad phase label.

### operator-mode

Use when the user asks what to do next, which AI to create, or how to continue safely.

Do this:

1. Read current state docs and machine state.
2. Detect drift between status files.
3. Confirm the current risk level, required quality gates, and evidence path.
4. If the state layer is missing, incomplete, or legacy-only, recommend `bootstrap-state` or `legacy-migration` instead of new work.
5. Identify the single highest-leverage next action.
6. Decide whether a new AI role is needed.
7. Output one copyable prompt if needed.
8. Say whether you are starting implementation now, and if not, name the exact blocker.

For active-project `tiny` plus `low-risk` work, prefer the fast path and avoid recommending repo-wide test passes or extra role creation by default.

### takeover-mode

Use when context is lost and a new conversation must resume from docs alone.

Do this:

1. Read the required files in order.
2. Restate role, active task, risk level, blocker, and exact next step.
3. Refuse to start coding if the docs are insufficient.
4. Tell the user which missing state must be written first.

## State Setup Subflows

### bootstrap-state

Use when:

- `AGENTS.md` is missing
- `docs/ai-collaboration/` is missing
- `.agent-state/current.yaml` is missing
- the project is new enough that no stable operating state exists

Do this:

1. run `scripts/scaffold_bootstrap_state.py` when deterministic scaffolding helps
2. create only the minimum file set
3. fill the files with current truth, not long history
4. keep placeholders explicit when facts are unknown

See [references/bootstrap-state.md](references/bootstrap-state.md).

### legacy-migration

Use when:

- the repository already has status docs, planning files, or hand-maintained logs
- the old docs are useful but not structured for takeover-safe operation
- chat history has been compensating for missing current-state structure

Do this:

1. inventory the old files
2. map each one to `current-truth`, `historical-source`, or `replace`
3. move only current truth into the new state layer
4. record unresolved conflicts instead of silently choosing a winner
5. keep old docs as reference until the new layer proves stable

See [references/legacy-migration.md](references/legacy-migration.md).

### change-scoped-hardening

Use when:

- the next slice changes code, build logic, deployment logic, or tests
- the user is fixing a bug or regression
- the task is high-risk, release-facing, or security-sensitive
- the current repo has weak or missing verification around the changed surface

Do this:

1. classify risk and name the changed surface
2. decide the minimum required quality gates
3. require regression coverage for the changed area
4. add mutation-style, negative, or adversarial checks when weak tests could let a bad patch pass
5. record evidence sources and remaining gaps in `VERIFICATION.md`
6. create cleanup follow-up for repeated AI slop or style drift
7. when a common high-risk slice needs a new AI handoff, reuse the matching template from [references/high-risk-prompt-templates.md](references/high-risk-prompt-templates.md)

See [references/change-scoped-hardening.md](references/change-scoped-hardening.md).

## Output Contract

Always output:

- current work item
- why now
- done signal
- if not coding now, the exact blocker
- current judgment
- current phase
- state action
- risk level
- required quality gates
- recommended collaboration mode
- single next step
- what not to do now
- whether to create a new AI
- a copyable prompt when needed

Render this contract in Simplified Chinese by default.
Keep the broad phase label secondary to the concrete slice or blocker.

See [references/output-contracts.md](references/output-contracts.md).

## Future Interfaces

Do not implement these automatically yet, but preserve room for them:

- MCP tool integration
- tool policy and confirmation boundaries
- security policy for write actions
- signer, approver, and executor metadata for future authorization chains

## Failure Conditions

Stop and warn instead of pushing forward when:

- state docs disagree
- no acceptance boundary exists
- no verification path exists
- a code-changing task has no named quality gates
- a high-risk task has no human review owner
- a bug or regression task has no evidence source such as logs, traces, screenshots, or failing commands
- the user is expanding scope without decision capture
- takeover state is too weak for safe continuation
- the workflow is repeating governance summaries without producing a new action, artifact, verification record, or decision

## Resources

- [references/mode-selection.md](references/mode-selection.md)
- [references/output-contracts.md](references/output-contracts.md)
- [references/document-minimums.md](references/document-minimums.md)
- [references/role-selection-rules.md](references/role-selection-rules.md)
- [references/bootstrap-state.md](references/bootstrap-state.md)
- [references/legacy-migration.md](references/legacy-migration.md)
- [references/change-scoped-hardening.md](references/change-scoped-hardening.md)
- [references/high-risk-prompt-templates.md](references/high-risk-prompt-templates.md)
