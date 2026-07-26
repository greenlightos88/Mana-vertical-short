#!/usr/bin/env python3
"""Build MANA submission screenplay artifacts from their Fountain sources."""

from __future__ import annotations

import re
from pathlib import Path

from render_fountain import build_pdf


ROOT = Path(__file__).resolve().parents[1]
CANONICAL_PRESENTATION = (
    ROOT / "episodes/season-01/E01/E01_script.fountain"
)
SUBMISSION = ROOT / "submission"
PRESENTATION_SOURCE = SUBMISSION / "MANA_E01_PRESENTATION.fountain"
PRESENTATION_PDF = SUBMISSION / "MANA_E01_PRESENTATION.pdf"
CONDENSED_SOURCE = SUBMISSION / "MANA_E01_CONDENSED.fountain"
CONDENSED_PDF = SUBMISSION / "MANA_E01_CONDENSED.pdf"


def externalize_presentation(source: str) -> str:
    revised, count = re.subn(
        r"(?m)^Draft status:.*$",
        "Draft status: INDUSTRY PRESENTATION DRAFT",
        source,
        count=1,
    )
    if count != 1:
        raise ValueError("canonical presentation is missing one Draft status")
    return revised


def main() -> None:
    SUBMISSION.mkdir(parents=True, exist_ok=True)

    presentation = externalize_presentation(
        CANONICAL_PRESENTATION.read_text(encoding="utf-8")
    )
    PRESENTATION_SOURCE.write_text(presentation, encoding="utf-8")

    if not CONDENSED_SOURCE.is_file():
        raise FileNotFoundError(CONDENSED_SOURCE)

    build_pdf(PRESENTATION_SOURCE, PRESENTATION_PDF)
    build_pdf(CONDENSED_SOURCE, CONDENSED_PDF)

    print(f"built: {PRESENTATION_SOURCE.relative_to(ROOT)}")
    print(f"built: {PRESENTATION_PDF.relative_to(ROOT)}")
    print(f"built: {CONDENSED_PDF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
