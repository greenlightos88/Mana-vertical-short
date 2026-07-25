#!/usr/bin/env python3
"""Render the restrained Fountain subset used by MANA into a review PDF."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)


SCENE_RE = re.compile(r"^(INT\.|EXT\.|INT/EXT\.|EXT/INT\.|I/E\.)")
TITLE_KEYS = {
    "Title",
    "Episode",
    "Written by",
    "Draft date",
    "Draft status",
    "Contact",
}


def escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", "<br/>")
    )


def parse_source(source: str) -> tuple[dict[str, str], list[str]]:
    lines = source.splitlines()
    metadata: dict[str, str] = {}
    index = 0

    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
            if metadata:
                break
            continue
        if ":" not in line:
            break
        key, value = line.split(":", 1)
        if key not in TITLE_KEYS:
            break
        metadata[key] = value.strip()
        index += 1

    body = "\n".join(lines[index:]).strip()
    blocks = [block.strip() for block in re.split(r"\n\s*\n", body) if block.strip()]
    return metadata, blocks


def is_character(block: str, next_block: str | None) -> bool:
    if next_block is None or "\n" in block:
        return False
    if SCENE_RE.match(block):
        return False
    if block.startswith(">") or block.startswith("#"):
        return False
    if ":" in block:
        return False
    if block in {"END OF EPISODE"}:
        return False
    letters = [char for char in block if char.isalpha()]
    return bool(letters) and block == block.upper()


def is_character_line(line: str) -> bool:
    if not line or SCENE_RE.match(line) or line.startswith(">") or ":" in line:
        return False
    letters = [char for char in line if char.isalpha()]
    return bool(letters) and line == line.upper()


def draw_page_number(canvas, doc) -> None:
    if doc.page <= 1:
        return
    canvas.saveState()
    canvas.setFont("Courier", 10)
    canvas.drawRightString(7.5 * inch, 10.35 * inch, f"{doc.page - 1}.")
    canvas.restoreState()


def build_pdf(source_path: Path, output_path: Path) -> None:
    metadata, blocks = parse_source(source_path.read_text(encoding="utf-8"))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    doc = BaseDocTemplate(
        str(output_path),
        pagesize=LETTER,
        leftMargin=1.5 * inch,
        rightMargin=1.0 * inch,
        topMargin=1.0 * inch,
        bottomMargin=1.0 * inch,
        title=metadata.get("Title", "MANA"),
        author=metadata.get("Written by", ""),
        subject=metadata.get("Episode", ""),
    )

    title_frame = Frame(
        1.0 * inch,
        1.0 * inch,
        6.5 * inch,
        9.0 * inch,
        id="title",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    script_frame = Frame(
        1.5 * inch,
        1.0 * inch,
        6.0 * inch,
        9.0 * inch,
        id="script",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    doc.addPageTemplates(
        [
            PageTemplate(id="Title", frames=[title_frame]),
            PageTemplate(id="Script", frames=[script_frame], onPage=draw_page_number),
        ]
    )

    base = dict(textColor="#000000")
    styles = {
        "title": ParagraphStyle(
            "Title",
            **base,
            fontName="Courier",
            fontSize=16,
            leading=18,
            alignment=TA_CENTER,
        ),
        "title_meta": ParagraphStyle(
            "TitleMeta",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=14,
            alignment=TA_CENTER,
        ),
        "action": ParagraphStyle(
            "Action",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=12,
            alignment=TA_LEFT,
            spaceAfter=12,
            allowWidows=0,
        ),
        "scene": ParagraphStyle(
            "Scene",
            **base,
            fontName="Courier-Bold",
            fontSize=12,
            leading=12,
            spaceBefore=12,
            spaceAfter=12,
            keepWithNext=True,
        ),
        "character": ParagraphStyle(
            "Character",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=12,
            leftIndent=2.2 * inch,
            spaceBefore=12,
            keepWithNext=True,
        ),
        "dialogue": ParagraphStyle(
            "Dialogue",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=12,
            leftIndent=1.0 * inch,
            rightIndent=1.3 * inch,
            spaceAfter=12,
            allowWidows=0,
        ),
        "parenthetical": ParagraphStyle(
            "Parenthetical",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=12,
            leftIndent=1.6 * inch,
            rightIndent=1.8 * inch,
            spaceAfter=0,
            keepWithNext=True,
        ),
        "transition": ParagraphStyle(
            "Transition",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=12,
            alignment=TA_RIGHT,
            spaceBefore=12,
            spaceAfter=12,
        ),
        "center": ParagraphStyle(
            "Center",
            **base,
            fontName="Courier",
            fontSize=12,
            leading=12,
            alignment=TA_CENTER,
            spaceAfter=12,
        ),
    }

    story = [
        Spacer(1, 2.75 * inch),
        Paragraph(escape(metadata.get("Title", "MANA").upper()), styles["title"]),
        Spacer(1, 0.22 * inch),
        Paragraph(escape(metadata.get("Episode", "")), styles["title_meta"]),
        Spacer(1, 1.1 * inch),
        Paragraph("Written by", styles["title_meta"]),
        Spacer(1, 0.08 * inch),
        Paragraph(escape(metadata.get("Written by", "")), styles["title_meta"]),
        Spacer(1, 1.1 * inch),
        Paragraph(escape(metadata.get("Draft status", "")), styles["title_meta"]),
        Spacer(1, 0.15 * inch),
        Paragraph(escape(metadata.get("Draft date", "")), styles["title_meta"]),
        NextPageTemplate("Script"),
        PageBreak(),
    ]

    index = 0
    while index < len(blocks):
        block = blocks[index]
        next_block = blocks[index + 1] if index + 1 < len(blocks) else None

        if block.startswith(">"):
            story.append(Paragraph(escape(block[1:].strip()), styles["transition"]))
            story.append(Spacer(1, 12))
        elif SCENE_RE.match(block):
            story.append(Paragraph(escape(block), styles["scene"]))
        elif block.startswith("(") and block.endswith(")"):
            story.append(Paragraph(escape(block), styles["parenthetical"]))
        elif "\n" in block and is_character_line(block.splitlines()[0].strip()):
            dialogue_lines = block.splitlines()
            story.append(
                Paragraph(escape(dialogue_lines[0].strip()), styles["character"])
            )
            remainder = "\n".join(dialogue_lines[1:]).strip()
            if remainder.startswith("("):
                parenthetical, separator, dialogue = remainder.partition("\n")
                story.append(Paragraph(escape(parenthetical), styles["parenthetical"]))
                if separator and dialogue.strip():
                    story.append(Paragraph(escape(dialogue.strip()), styles["dialogue"]))
            else:
                story.append(Paragraph(escape(remainder), styles["dialogue"]))
        elif is_character(block, next_block):
            story.append(Paragraph(escape(block), styles["character"]))
            if next_block is not None:
                story.append(Paragraph(escape(next_block), styles["dialogue"]))
                index += 1
        elif (
            block == block.upper()
            and len(block.splitlines()) <= 3
            and len(block) < 90
        ):
            story.append(Paragraph(escape(block), styles["center"]))
        else:
            story.append(Paragraph(escape(block), styles["action"]))
        index += 1

    doc.build(story)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: render_fountain.py SOURCE.fountain OUTPUT.pdf")
    build_pdf(Path(sys.argv[1]), Path(sys.argv[2]))


if __name__ == "__main__":
    main()
