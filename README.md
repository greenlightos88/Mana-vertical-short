# MANA

Prestige vertical-short action drama about three independent professional
fighters who become linked by an injectable game system that no institution
fully controls.

> The world is real. Mana is the intrusion that makes reality negotiable.

## Current status

- Repository foundation: **UNDER REVIEW**
- Episodes 1–3 movement: **PROVISIONAL**
- Episode 1 scene design: **UNDER REVIEW**
- Episode 1 screenplay: **PROVISIONAL DRAFT / UNDER REVIEW**
- Proof-of-concept audit: **COMPLETE**
- Industry submission package: **IN DEVELOPMENT**
- Latest approved screenplay: none
- Current review PDF:
  `episodes/season-01/E01/E01_script.pdf`

Nothing becomes approved canon merely because it is committed or rendered.

## Authority map

1. Canonical Fountain screenplay source
2. `PROJECT_CONSTITUTION.md`
3. Current continuity and active decisions
4. Latest explicitly approved user instruction
5. Generated review PDF
6. Archived or superseded material

The complete governing brief is
`development/handoffs/MANA_MASTER_HANDOFF.md`.

## Project configuration

```text
PROJECT TITLE: MANA
REPOSITORY: greenlightos88/Mana-vertical-short
CANONICAL MANUSCRIPT PATH: episodes/season-01/E##/E##_script.fountain
CANONICAL FORMAT: Fountain
PROJECT MEMORY: root bibles plus /continuity and /docs
OUTPUT DIRECTORY: episodes/season-01/E## and /output/pdf
LIVING REVIEW OUTPUT: episodes/season-01/E##/E##_script.pdf
BUILD COMMAND: scripts/render_fountain.py SOURCE OUTPUT
VALIDATION COMMANDS: scripts/validate_project.py; visual PDF inspection
ARCHIVE CONVENTION: archive/previous-drafts/YYYY-MM-DD_description
BRANCH CONVENTION: agent/<coherent-scope>
COMMIT CONVENTION: concise descriptive imperative
PULL-REQUEST POLICY: draft PR; user approval required before canon
NEVER EDIT MANUALLY: generated screenplay PDFs
CURRENT ASSIGNMENT: validate and package the elevated Episode 1 proof of concept
```

## Working file map

- `PROJECT_CONSTITUTION.md` — non-negotiable dramatic rules
- `STORY_BIBLE.md` — series identity and dramatic engine
- `CHARACTER_BIBLE.md` — principal psychology and relationships
- `MANA_SYSTEM.md` — established system rules and labelled hypotheses
- `CONTINUITY.md` — present-tense story state
- `DECISION_LOG.md` — durable decision history
- `OPEN_QUESTIONS.md` — unresolved variables
- `MOTIF_LEDGER.md` — controlled recurring visual and sonic language
- `NEXT_MOVEMENT.md` — one immediate writing objective
- `REJECTED_APPROACHES.md` — discarded directions and reasons
- `PRODUCTION_NOTES.md` — vertical and practical production guidance

## Immediate next task

Render and visually validate the revised presentation screenplay, reconcile the
external submission documents to it and test whether the condensed proof
retains emotional causality.

Only explicit creator approval can label Episode 1 approved canon.
