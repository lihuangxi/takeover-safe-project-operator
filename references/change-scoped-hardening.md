# Change-Scoped Hardening

Use this subflow when the next slice changes production code, tests, build logic, deployment behavior, security posture, or user-facing workflows.

## Goal

Make the next change safer before implementation expands.
Treat verification as a scoped engineering task, not a post-hoc checkbox.

## Trigger Conditions

Run `change-scoped-hardening` when any of these are true:

- the task changes code or configuration beyond a trivial comment-only edit
- the task fixes a bug, regression, flaky test, or production incident
- the changed area lacks direct regression coverage
- the task touches authentication, authorization, database migrations, permissions, external APIs, build scripts, release pipelines, or dependency upgrades
- the project keeps accumulating AI-authored style drift or cleanup debt

Do not force the full hardening path for `tiny` plus `low-risk` work when all of these are true:

- the change stays inside the accepted scope
- the changed surface is isolated
- no high-risk area is touched
- a direct targeted verification step is obvious
- the state layer is already healthy

## Required Outputs

Before or alongside implementation, capture:

- changed surface
- risk level: `low`, `medium`, `high`, or `critical`
- required quality gates
- required evidence sources
- whether human review is mandatory
- cleanup follow-up if the patch introduces or reveals slop

## Default Quality Gates

For code-changing work, require the strongest subset the repository can actually run:

- `build`
- `typecheck`
- `unit`
- `integration`
- `static-analysis`
- `security-scan`

If one of these does not exist yet, record the gap and create the smallest viable guardrail before broadening scope.

For `tiny` plus `low-risk` work, prefer:

- one direct regression check for the changed module or user journey
- one cheap structural gate such as targeted `typecheck`, `unit`, or `lint`
- repo-wide suites only at checkpoints, before merge, or after risk escalation

## Change-Scoped Verification Rules

1. Name the changed modules or user journeys explicitly.
2. Add at least one direct regression check for the changed area.
3. Prefer negative, adversarial, or mutation-style checks when weak tests could let a bad patch pass.
4. Record commands, evidence paths, and remaining gaps in `VERIFICATION.md`.
5. Do not mark the task `verified` if the evidence only proves "the old tests stayed green."

For `tiny` plus `low-risk` work:

1. keep the evidence short but explicit
2. prefer targeted commands over full-suite commands
3. escalate to the standard path if no direct regression check is possible
4. escalate immediately if the changed surface expands during implementation

## Human Review Triggers

Require explicit human review for:

- authentication and authorization
- database schema or migration changes
- permission boundaries
- external API contracts
- build or deployment scripts
- dependency upgrades with meaningful blast radius
- any `high` or `critical` task

## Observability Evidence

For bug, incident, or regression work, prefer concrete evidence before editing:

- failing command output
- logs
- traces
- screenshots
- browser reproduction notes
- metrics or alerts

If none exist, say so clearly and recommend capturing the minimum viable evidence first.

## Reusable Prompt Templates

For common high-risk slices, reuse these prompt templates instead of improvising:

- `assets/prompts/auth-change-prompt.txt`
- `assets/prompts/database-change-prompt.txt`
- `assets/prompts/dependency-upgrade-prompt.txt`
- `assets/prompts/production-bugfix-prompt.txt`

## Hygiene Loop

When the same class of issue repeats, create a cleanup follow-up such as:

- style normalization
- dead code removal
- flaky test repair
- lint rule addition
- runbook update
- architecture note update

Do not hide this work inside the feature task if it would blur acceptance.

## Checkpoints

Run the broader suite and fuller state sync at these checkpoints:

- before handoff
- before merge or release
- after a batch of tiny slices
- when a low-risk task becomes medium or high risk
