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

    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)

    print(f"PASS: {len(REQUIRED)} required files and Fountain invariants")


if __name__ == "__main__":
    main()

