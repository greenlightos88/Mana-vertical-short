# MANA — Proof-of-Concept Validation

**Validation date:** July 25, 2026
**Branch:** `agent/elevate-proof-of-concept`
**Result:** PASS

## Repository validation

Command:

```text
python3 scripts/build_submission.py
python3 scripts/validate_project.py
```

Result:

```text
PASS: 31 required files, Fountain invariants, submission sync and external
placeholder checks
```

The validation confirms:

- all required internal and submission files exist and are non-empty;
- canonical Episode 1 Fountain metadata and end marker are present;
- the internal screenplay remains explicitly provisional;
- the submission presentation source matches the canonical screenplay except
  for the external draft-status line;
- the condensed proof retains its required dramatic markers;
- and external documents contain no unfinished placeholder labels.

## PDF results

| Artifact | Pages | Page size | Visual result |
|---|---:|---|---|
| Canonical Episode 1 review PDF | 12 including title | US Letter | PASS |
| Submission presentation PDF | 12 including title | US Letter | PASS |
| Submission condensed PDF | 6 including title | US Letter | PASS |

The canonical presentation was rendered to page images and inspected across all
pages. Title typography, margins, scene headings, dialogue blocks, transitions,
page numbers and the final page are clean.

The submission presentation title page was inspected separately. Pages 2–12
were rendered at the same resolution as the canonical presentation and matched
pixel-for-pixel.

All six condensed pages were rendered and visually inspected. No clipped text,
overlap, missing dialogue indentation, broken title metadata or blank overflow
page remains.

## Extracted-text checks

Both submission PDFs were reopened through Poppler text extraction.

Required presentation markers found:

- `SERA: YOU PROMISED. BRING MINE HOME.`
- `PLAYERS ACTIVE: TWO`
- `MATCH COMPLETE`
- `Wasn't yours.`
- `RECOVER TOGETHER`

Required condensed markers found:

- `SERA: YOU PROMISED. BRING MINE HOME.`
- `PLAYERS ACTIVE: TWO`
- `MATCH COMPLETE`
- `Wasn't yours.`
- `END OF PROOF`

## External-language review

The one-page, series overview, visual-language document and production overview
were scanned for:

- unfinished placeholders;
- unsupported confirmed-distributor language;
- Netflix attachment, commission or partnership claims;
- and internal process terms inappropriate for external readers.

Result: PASS.

The documents state that MANA is independently developed and do not represent a
confirmed distributor relationship.

## Source and output integrity

```text
c6199e2ba8985d5624c496172333f8d274d240a3b7b02491c0845482caa498e4
  episodes/season-01/E01/E01_script.fountain

915b65a269b9aa736a36c6a5197d39017ed8daa9328cdb59782a8e9a72ab828c
  episodes/season-01/E01/E01_script.pdf
  output/pdf/MANA_E01_LAST_PLAYER_ACTIVE.pdf

ae11f8858637a2e656f91e82fa6ab3be1ef612f1535f5bc8c8f7b497decaa439
  submission/MANA_E01_PRESENTATION.fountain

818f1b3cbf8a2a9d8e08ff42b91bf3da89144a11b08dcb29163149019d46945c
  submission/MANA_E01_PRESENTATION.pdf

5cff9ea18b47fd32ee5475d36c46d6fc4305d76e9e9f984d9a26bf2acccbfc04
  submission/MANA_E01_CONDENSED.fountain

a0621225821244a8c1c6fe060f57507be1af9f97c2c41446b28ab60dff91b31b
  submission/MANA_E01_CONDENSED.pdf
```

The two internal presentation PDF locations are byte-for-byte identical.

## Runtime strategy result

- Presentation: 11 screenplay pages plus title, designed for approximately
  seven-to-nine minutes of action-led screen time.
- Condensed: 5 screenplay pages plus title, designed for approximately
  three-to-five minutes.

The condensed proof is a complete mini-drama. It is not a trailer, montage or
replacement canonical episode.

## Remaining creator approvals

Validation does not convert provisional choices into canon. Creator approval is
still required for:

- Sera's exact relationship to the Acrobat;
- the dose debt as final backstory;
- the freight-transfer annex;
- the three Episode 1 adaptations;
- the ceramic execution tool;
- the surviving Cleaner;
- sparse system text;
- the presentation runtime;
- and the condensed proof's role in external outreach.
