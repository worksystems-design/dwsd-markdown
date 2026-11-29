# CLAUDE.md — working on dwsd-markdown

This repository is the **DWSD reference** — a Markdown spec for describing an
organization as a folder of Markdown files. It is a **public** repo, written for both
**humans and AI agents**.

## Hard rules

- **Public repo — keep everything publishable.** No secrets, no internal or customer
  project names. **DWSD** = *Dynamic Work Systems Design*.
- **English (US) only.** Translations, if ever, are a deliberate future restructuring —
  not a parallel tree maintained now.
- Inspirations (Sociocracy 3.0, Flight Levels, Ladder of Inference,
  Management 3.0, ADR/MADR, John Cutler's Mandate Levels) are cited as **inspiration, not dogma** — adapted, not copied.
- Keep it **crisp and technical**.

## Layout

- `README.md` — landing + type index.
- `conventions.md` — rules for every entity (authoritative).
- `types/<type>.md` — one spec page per type.
- `templates/<type>.md` — bare copy-paste skeletons (+ `meeting.mw` Markwhen sibling).
- `examples/<org>/` — worked example organizations (full instances; e.g. `goldcrust-bakery/`).
- `CHANGELOG.md` — model & convention decisions; `Format: x.y.z` on entries that change the format.
- `contracts/<major>.<minor>.json` — the checkable part of each format version, as data for tools.
  Since 1.4 it names each type's fields; a change to a type page's Frontmatter table changes
  the newest contract in the same commit (a new minor if the contract is already published).
  `python contracts/check-fields.py` reports drift between the two.
- `portable/dwsd-format/` — the same format knowledge as one host-neutral skill (SKILL.md +
  `references/`), for hosts without this repo or the plugin (e.g. skills over MCP). **Generated** by
  `python contracts/build-portable-skill.py` from the guide, contract, conventions, types and templates;
  never edit it by hand. `check-fields.py` reports drift.
- `.claude-plugin/`, `skills/` — the **`dwsd-md`** Claude Code plugin: thin
  reading, authoring + validation skills (`dwsd-format`, `org-read`, `org-validate`,
  `org-new`, `explore-example-org`, `extract-mandates`, `extract-interactions`) that point back at the files above via the **spec root**
  (`${CLAUDE_PLUGIN_ROOT}` in Claude Code; no duplication). Skills are written
  host-neutral — verbs, not tool names — so other hosts can vendor them. Heavier tooling
  (parser, rendering, the change-accompaniment workflow) stays out of scope. **Bump the plugin version** (`version` in both
  `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, kept equal) whenever
  skills, templates, types or examples change — `claude plugin update` compares the version
  string, not the commit, and silently keeps the old cache otherwise.

## The model (summary — `conventions.md` is authoritative)

- **One file = one entity.** The `type:` field decides the type, not the folder. Each type
  lives in a flat plural folder (`individuals/`, `signals/`, …).
- **Three conceptual categories — NOT folders:** `structure` (individual, role, unit,
  work-system, ai-agent, automation), `flow` (interaction, meeting, agreement, mandate, flight-item-type,
  flight-route, visualization), `change` (signal, insight, driver, proposal,
  organizational-decision-record — these *look at* the org and decide about it). The change
  category spans two phases: **Assess** (signal/insight/driver) and **Design**
  (proposal/ODR).
- **Keys are kebab-case.** `flightlevel` is one word. Subtype/kind discriminators are
  named `<base>-type` (`visualization-type`, `unit-type`, `agreement-type`,
  `interaction-type`) and may hold a single token **or a YAML list** (e.g.
  `unit-type: [team, work-system]`).
- **Relationships are wikilinks** (`[[Target]]`). `reports-to` (individuals only) =
  structure; `member-of` (individuals + units) = structure (membership); `contributes-to` = flow. `derived-from` and `delegator` are
  **metadata** (no parser relationship type yet), not typed edges.
- **Ladder of Inference (through the change category):** signal → insight → driver →
  proposal → `organizational-decision-record` → agreement(s). The ODR (ADR-style) is the
  recorded decision; the agreements it produces carry on operationally and name it via
  `derived-from`, which makes a decision's bundle readable in reverse.
- **`unit`** is the base structural type; a unit whose `unit-type` includes `work-system`
  (and which carries a `flightlevel`) is a **work system**. A unit is any named grouping
  (team, R&D dept, SAFe ART, …), nestable.
- **`meeting`** is an `interaction` of `interaction-type: meeting`; it bundles a **list of
  interactions** (a meeting "container"), each with its outcome. Any interaction may
  optionally use the same four framing questions.
- **`same-as`** (earlier `sources`) is documented only in `conventions.md` — don't repeat it on
  type pages. It points out of the org (counterparts in other systems), it is not a relationship.
- **Out of scope:** the change-accompaniment *workflow* (facilitation, consent process) is
  an application concern, not this spec.

## Spec page shape (keep consistent)

Intro one-liner → `**Serialized type:**` → `## Frontmatter` table (Field / Required /
Format / Meaning) → `## Relationships` → `## Body` (often a section table) → `## Example`
(self-contained markdown) → `## Reading it` (how to read one: the question it answers,
where to look, links and backlinks, which picture shows it) → `## Notes`. **No folder line** on pages — the folder/category
convention lives in `conventions.md`.

## Open / preliminary

- `ai-agent` is **preliminary** — a "surface" concept, still evolving; `bound-to` anchor
  convention to be revisited.
- `action` (the to-do that falls out of a design decision) — parked.
- "Concerns" means *attention areas* on `role` but *objections* on `agreement` — align or
  leave context-dependent (open).
- `organizational-decision-record` placement may still evolve.
- An interaction **board-related / supporting** classifier (and a pointer to a specific board
  column), plus a meeting **`participants`** field, are **deferred** — may emerge later.
