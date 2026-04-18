#!/usr/bin/env python3
"""Scaffold a minimum takeover-safe project state layer."""

from __future__ import annotations

import argparse
from pathlib import Path
from textwrap import dedent


def _project_name(repo_root: Path) -> str:
    return repo_root.name or "project"


def _templates(project_name: str) -> dict[str, str]:
    return {
        "AGENTS.md": dedent(
            f"""\
            # AGENTS

            This file is the top-level AI operating entrypoint for `{project_name}`.

            ## Read Order

            1. `AGENTS.md`
            2. `docs/ai-collaboration/CURRENT.md`
            3. `docs/ai-collaboration/TASK_BOARD.md`
            4. `docs/ai-collaboration/ACCEPTANCE.md`
            5. `docs/ai-collaboration/QUALITY_GATES.md`
            6. `docs/ai-collaboration/VERIFICATION.md`
            7. `docs/ai-collaboration/HANDOFF_LEDGER.md`
            8. `docs/ai-collaboration/roles/<role>.md`
            9. `.agent-state/current.yaml`

            ## Current Constraint

            [TODO: write the current operating constraint and source-of-truth notes]

            ## Quality Safety Notes

            - Read `docs/ai-collaboration/QUALITY_GATES.md` before changing code.
            - Do not mark work complete without verification evidence.
            - Require human review for high-risk changes.

            ## Roles

            - orchestrator
            - builder
            - qa
            """
        ),
        "docs/ai-collaboration/CURRENT.md": dedent(
            """\
            # CURRENT

            ## Current Judgment

            [TODO]

            ## Current Objective

            [TODO]

            ## Non-Goals

            - [TODO]

            ## Current Highest-Priority Task

            [TODO]

            ## Current Risk Level

            [TODO]

            ## Current Blocker

            [TODO]
            """
        ),
        "docs/ai-collaboration/TASK_BOARD.md": dedent(
            """\
            # TASK BOARD

            | Task ID | Task | Owner | Status | Risk | Required Gates | Dependency | Evidence | Cleanup Follow-Up | Done When |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            | T-001 | [TODO] | orchestrator | ready | [TODO] | [TODO] | none | [TODO] | [TODO] | [TODO] |
            """
        ),
        "docs/ai-collaboration/CHANGELOG.md": "# CHANGELOG\n\n## Initial bootstrap\n\n- Created the minimum takeover-safe state layer.\n",
        "docs/ai-collaboration/ACCEPTANCE.md": dedent(
            """\
            # ACCEPTANCE

            ## Current Acceptance Boundary

            [TODO]

            ## Acceptance Checks

            | ID | Check | Type | Status | Notes |
            | --- | --- | --- | --- | --- |
            | A-001 | [TODO] | automated | pending | [TODO] |
            | A-002 | [TODO] | human | pending | [TODO] |
            """
        ),
        "docs/ai-collaboration/QUALITY_GATES.md": dedent(
            """\
            # QUALITY GATES

            ## Default Gates

            | Gate | Required | Command or Source | Notes |
            | --- | --- | --- | --- |
            | build | yes | [TODO] | [TODO] |
            | typecheck | yes | [TODO] | [TODO] |
            | unit | yes | [TODO] | [TODO] |
            | integration | yes | [TODO] | [TODO] |
            | static-analysis | yes | [TODO] | [TODO] |
            | security-scan | yes | [TODO] | [TODO] |

            ## Risk Tiers

            | Level | Meaning | Extra Requirements |
            | --- | --- | --- |
            | low | narrow, low-blast-radius change | direct regression check |
            | medium | visible behavior or multi-file change | direct regression plus scoped review |
            | high | sensitive surface or high regression risk | human review and evidence bundle |
            | critical | security, data, auth, release, or migration risk | human review, evidence bundle, rollback plan |

            ## Human Review Triggers

            - authentication or authorization changes
            - database schema or migration changes
            - external API contract changes
            - permission boundary changes
            - build, release, or deployment script changes
            - dependency upgrades with meaningful blast radius

            ## Observability Evidence Sources

            - failing commands
            - logs
            - traces
            - screenshots
            - browser reproduction notes
            - metrics or alerts

            ## Cleanup Follow-Up Rules

            - record repeated AI slop as a separate follow-up task
            - update lint, runbook, or architecture notes when the same issue repeats
            """
        ),
        "docs/ai-collaboration/VERIFICATION.md": dedent(
            """\
            # VERIFICATION

            ## Current Verification State

            No verification has been recorded yet.

            | Date | Scope | Method or Command | Evidence | Result | Remaining Gaps |
            | --- | --- | --- | --- | --- | --- |
            | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |
            """
        ),
        "docs/ai-collaboration/HANDOFF_LEDGER.md": dedent(
            """\
            # HANDOFF LEDGER

            ## Initial bootstrap

            - role: `orchestrator`
            - objective: create the minimum takeover-safe state layer
            - what changed: initialized AGENTS, state docs, role files, and machine state
            - what is currently true now: the project can begin structured operation
            - risk level: `[TODO]`
            - required gates: `[TODO]`
            - blockers: [TODO]
            - files in play: `AGENTS.md`, `docs/ai-collaboration/`, `.agent-state/current.yaml`
            - exact next step: [TODO]
            """
        ),
        "docs/ai-collaboration/roles/orchestrator.md": dedent(
            """\
            # orchestrator

            ## Current Status

            active

            ## Active Task

            [TODO]

            ## Owned Scope

            - AGENTS
            - CURRENT
            - TASK BOARD
            - CHANGELOG
            - QUALITY GATES
            - HANDOFF LEDGER

            ## Risk Level

            [TODO]

            ## Required Gates

            - [TODO]

            ## Evidence To Collect

            - [TODO]

            ## Files In Play

            - AGENTS.md
            - docs/ai-collaboration/CURRENT.md
            - docs/ai-collaboration/TASK_BOARD.md

            ## Blockers

            - [TODO]

            ## Exact Next Step

            [TODO]
            """
        ),
        "docs/ai-collaboration/roles/builder.md": dedent(
            """\
            # builder

            ## Current Status

            paused

            ## Active Task

            [TODO]

            ## Owned Scope

            - implementation slice

            ## Risk Level

            [TODO]

            ## Required Gates

            - [TODO]

            ## Evidence To Collect

            - [TODO]

            ## Files In Play

            - [TODO]

            ## Blockers

            - [TODO]

            ## Exact Next Step

            [TODO]
            """
        ),
        "docs/ai-collaboration/roles/qa.md": dedent(
            """\
            # qa

            ## Current Status

            paused

            ## Active Task

            [TODO]

            ## Owned Scope

            - acceptance
            - verification
            - human review readiness

            ## Risk Level

            [TODO]

            ## Required Gates

            - [TODO]

            ## Evidence To Collect

            - [TODO]

            ## Files In Play

            - docs/ai-collaboration/ACCEPTANCE.md
            - docs/ai-collaboration/QUALITY_GATES.md
            - docs/ai-collaboration/VERIFICATION.md

            ## Blockers

            - [TODO]

            ## Exact Next Step

            [TODO]
            """
        ),
        ".agent-state/current.yaml": dedent(
            """\
            phase: "intake"
            objective: "[TODO]"
            active_role: "orchestrator"
            active_task: "[TODO]"
            status: "ready"
            top_blocker: "[TODO]"
            risk_level: "[TODO]"
            required_gates:
              - "[TODO]"
            human_review_required: false
            evidence_paths:
              - "[TODO]"
            cleanup_followups:
              - "[TODO]"
            next_step: "[TODO]"
            last_updated: "[TODO]"
            """
        ),
    }


def scaffold(repo_root: Path, project_name: str, replace_existing: bool) -> list[Path]:
    created: list[Path] = []
    for relative, contents in _templates(project_name).items():
        target = repo_root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and not replace_existing:
            continue
        target.write_text(contents, encoding="utf-8")
        created.append(target)
    return created


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a minimum takeover-safe state layer.")
    parser.add_argument("--repo-root", required=True, help="Repository root to scaffold into.")
    parser.add_argument("--project-name", help="Optional project name override.")
    parser.add_argument(
        "--replace-existing",
        action="store_true",
        help="Overwrite existing bootstrap files instead of keeping them.",
    )
    args = parser.parse_args()

    repo_root = Path(args.repo_root).expanduser().resolve()
    project_name = args.project_name or _project_name(repo_root)

    created = scaffold(repo_root, project_name, args.replace_existing)
    for path in created:
        print(path)
    if not created:
        print("No files created; bootstrap files already exist.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
