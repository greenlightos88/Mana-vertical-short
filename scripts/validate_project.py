#!/usr/bin/env python3
"""Validate required MANA repository structure and core Fountain invariants."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "PROJECT_CONSTITUTION.md",
    "STORY_BIBLE.md",
    "CHARACTER_BIBLE.md",
    "MANA_SYSTEM.md",
    "CONTINUITY.md",
    "DECISION_LOG.md",
    "OPEN_QUESTIONS.md",
    "REJECTED_APPROACHES.md",
    "MOTIF_LEDGER.md",
    "NEXT_MOVEMENT.md",
    "PRODUCTION_NOTES.md",
    "development/handoffs/MANA_MASTER_HANDOFF.md",
    "episodes/season-01/E01/E01_outline.md",
    "episodes/season-01/E01/E01_scene_design.md",
    "episodes/season-01/E01/E01_script.fountain",
    "PERFORMANCE_BIBLE.md",
    "EMOTIONAL_LEDGER.md",
    "IMAGE_LEDGER.md",
    "AUDIENCE_RETENTION_AUDIT.md",
    "development/audits/MANA_PROOF_OF_CONCEPT_AUDIT.md",
    "submission/README.md",
    "submission/MANA_ONE_PAGE.md",
    "submission/MANA_SERIES_OVERVIEW.md",
    "submission/MANA_E01_PRESENTATION.fountain",
    "submission/MANA_E01_PRESENTATION.pdf",
    "submission/MANA_E01_CONDENSED.fountain",
    "submission/MANA_E01_CONDENSED.pdf",
    "submission/MANA_VISUAL_LANGUAGE.md",
    "submission/MANA_PRODUCTION_OVERVIEW.md",
    "submission/INTERNAL_REVIEW_CHECKLIST.md",
]


def main() -> None:
    errors: list[str] = []
    for relative in REQUIRED:
        path = ROOT / relative
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"missing or empty: {relative}")

    fountain = ROOT / "episodes/season-01/E01/E01_script.fountain"
    if fountain.is_file():
        text = fountain.read_text(encoding="utf-8")
        for field in ["Title:", "Episode:", "Written by:", "Draft status:"]:
            if field not in text[:500]:
                errors.append(f"missing Fountain title field: {field}")
        if not re.search(r"(?m)^INT\.", text):
            errors.append("no INT. scene heading")
        if "END OF EPISODE" not in text:
            errors.append("missing end marker")
        if "PROVISIONAL — NOT CANON" not in text:
            errors.append("draft status is not explicit")

    presentation = ROOT / "submission/MANA_E01_PRESENTATION.fountain"
    if fountain.is_file() and presentation.is_file():
        canonical_text = fountain.read_text(encoding="utf-8")
        presentation_text = presentation.read_text(encoding="utf-8")
        expected = re.sub(
            r"(?m)^Draft status:.*$",
            "Draft status: INDUSTRY PRESENTATION DRAFT",
            canonical_text,
            count=1,
        )
        if presentation_text != expected:
            errors.append("submission presentation is not synced to canonical source")

    condensed = ROOT / "submission/MANA_E01_CONDENSED.fountain"
    if condensed.is_file():
        condensed_text = condensed.read_text(encoding="utf-8")
        for marker in [
            "SERA: YOU PROMISED. BRING MINE HOME.",
            "PLAYERS ACTIVE: TWO",
            "MATCH COMPLETE",
            "Wasn't yours.",
            "END OF PROOF",
        ]:
            if marker not in condensed_text:
                errors.append(f"condensed proof missing marker: {marker}")

    external_files = [
        ROOT / "submission/MANA_ONE_PAGE.md",
        ROOT / "submission/MANA_SERIES_OVERVIEW.md",
        ROOT / "submission/MANA_VISUAL_LANGUAGE.md",
        ROOT / "submission/MANA_PRODUCTION_OVERVIEW.md",
    ]
    for path in external_files:
        if not path.is_file():
            continue
        external_text = path.read_text(encoding="utf-8")
        if re.search(r"\b(TBD|PLACEHOLDER|INSERT HERE)\b", external_text, re.I):
            errors.append(f"external placeholder remains: {path.relative_to(ROOT)}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)

    print(
        f"PASS: {len(REQUIRED)} required files, Fountain invariants, "
        "submission sync and external placeholder checks"
    )


if __name__ == "__main__":
    main()
