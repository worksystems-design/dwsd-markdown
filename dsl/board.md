# Board DSL (`dwsd.board`)

A board shows how work flows through a work system — a Kanban board, a Scrum board or any
other picture of the flow: columns from left to right, optional lanes and groups, and the
agreements and interactions that hold at each place. It is plain YAML, in a
fenced block of a [`visualization`](../types/visualization.md) file
(`visualization-type: board`) or in a file of its own.

**Normative.** This page, [`board/board.schema.json`](board/board.schema.json) and the
cases in [`board/conformance/`](board/conformance/) define the structure. The tables below
are generated from [`board/board.keys.json`](board/board.keys.json); edit the key list,
not the tables. What a renderer draws, and how an editor behaves, is not part of it.

## The fence

- Tag `dwsd.board`; also read: `dwsd-board`, `wsd.board`, `wsd-board`, without regard to
  case. Write `dwsd.board`. A board in a file of its own has the extension `.dwsd-board`.
- The block is **one YAML mapping**. A syntax error, a duplicate key, several documents or a
  `!!` tag make the board empty, with `board.syntax-error`. A root that is not a mapping is
  an empty board.
- `title:` names the board; locators address it through it or the fence id (see
  [conventions](../conventions.md) › Relationship fields).

## Correct and tolerant

The schema says what a **correct** board is: what a writer produces and a validator checks.
A **reader** stays tolerant, as everywhere in the format: it ignores a key it does not
know, and a value of the wrong kind is read as absent. Where today's reference reader does
that without a word, [`board/board.parser-lags.json`](board/board.parser-lags.json) lists
it; a reader should warn there.

- **Unknown keys** are allowed and ignored, at every level.
- **Columns, lanes and sections** may be written as a bare name (`- Backlog`) or as a
  mapping with `name:`. A column entry with `columns:` or `groups:` and no `split:` is a
  group.
- **Groups** nest at most three deep.

## Structure

<!-- generated from board.keys.json — do not edit by hand -->

### Keys

| Path | Form | Required | Aliases | Codes |
|---|---|---|---|---|
| `board › aging` | a non-blank string |  |  |  |
| `board › agreements` | a non-blank string or a list of non-blank strings |  |  | `board.agreements-invalid`, `board.unresolved-ref`, `board.note-ambiguous`, `board.change-entity-in-agreements` |
| `board › columns[]` | a list of column entries |  |  |  |
| `board › flightlevel` | one of FL1, FL2, FL3 |  |  | `board.invalid-flightlevel` |
| `board › groups[]` | a list of group entries |  |  | `board.invalid-group`, `board.nested-too-deep` |
| `board › interactions` | a list of non-blank strings |  |  | `board.interactions-invalid` |
| `board › lanes[]` | a list of lane entries |  |  |  |
| `board › notes[]` | a list of note entries |  |  |  |
| `board › tags` | a list of non-blank strings |  |  |  |
| `board › timebox` | a non-blank string |  |  | `board.timebox-in-past` |
| `board › title` | a non-blank string |  |  |  |
| `board › notes[] › author` | a non-blank string |  |  |  |
| `board › notes[] › on` | a non-blank position locator string | yes |  | `board.note-orphan` |
| `board › notes[] › resolved` | true or false |  |  |  |
| `board › notes[] › text` | a string |  |  |  |
| `board › columns[] › aging` | a non-blank string |  |  |  |
| `board › columns[] › agreements` | a non-blank string or a list of non-blank strings |  |  | `board.agreements-invalid`, `board.unresolved-ref`, `board.note-ambiguous`, `board.change-entity-in-agreements` |
| `board › columns[] › group` | a non-blank string or a list of non-blank strings |  |  | `board.nested-group-too-deep` |
| `board › columns[] › interactions` | a list of non-blank strings |  |  | `board.interactions-invalid` |
| `board › columns[] › max-returns` | an integer >= 0 |  | `max_returns` |  |
| `board › columns[] › name` | a non-blank string | yes |  | `board.invalid-column` |
| `board › columns[] › split` | a mapping (split) |  |  | `board.invalid-split` |
| `board › columns[] › status-category` | one of to-do, in-progress, done, waiting, assess |  |  | `board.invalid-status-category` |
| `board › columns[] › tags` | a list of non-blank strings |  |  |  |
| `board › columns[] › wip` | an integer >= 0, or a list of two integers >= 0 [min, max] |  |  | `board.invalid-wip`, `board.invalid-wip-range` |
| `board › columns[] › split › direction` | one of horizontal, vertical |  |  | `board.invalid-split` |
| `board › columns[] › split › of[]` | a list of section entries | yes |  |  |
| `board › columns[] › split › of[] › aging` | a non-blank string |  |  |  |
| `board › columns[] › split › of[] › agreements` | a non-blank string or a list of non-blank strings |  |  | `board.agreements-invalid`, `board.unresolved-ref`, `board.note-ambiguous`, `board.change-entity-in-agreements` |
| `board › columns[] › split › of[] › interactions` | a list of non-blank strings |  |  | `board.interactions-invalid` |
| `board › columns[] › split › of[] › name` | a non-blank string | yes |  | `board.invalid-split` |
| `board › columns[] › split › of[] › status-category` | one of to-do, in-progress, done, waiting, assess |  |  | `board.invalid-status-category` |
| `board › columns[] › split › of[] › wip` | an integer >= 0, or a list of two integers >= 0 [min, max] |  |  | `board.invalid-wip`, `board.invalid-wip-range` |
| `board › lanes[] › agreements` | a non-blank string or a list of non-blank strings |  |  | `board.agreements-invalid`, `board.unresolved-ref`, `board.note-ambiguous`, `board.change-entity-in-agreements` |
| `board › lanes[] › columns[]` | a list of column entries |  |  |  |
| `board › lanes[] › groups[]` | a list of group entries |  |  | `board.invalid-group` |
| `board › lanes[] › interactions` | a list of non-blank strings |  |  | `board.interactions-invalid` |
| `board › lanes[] › name` | a non-blank string | yes |  | `board.invalid-lane` |
| `board › lanes[] › status-category` | one of to-do, in-progress, done, waiting, assess |  |  | `board.invalid-status-category` |
| `board › lanes[] › tags` | a list of non-blank strings |  |  |  |
| `board › lanes[] › type` | one of named, assignee, expedite |  |  | `board.unknown-lane-type` |
| `board › lanes[] › wip` | an integer >= 0, or a list of two integers >= 0 [min, max] |  |  | `board.invalid-wip`, `board.invalid-wip-range`, `board.lane-wip-on-non-named` |
| `board › groups[] › agreements` | a non-blank string or a list of non-blank strings |  |  | `board.agreements-invalid`, `board.unresolved-ref`, `board.note-ambiguous`, `board.change-entity-in-agreements` |
| `board › groups[] › columns[]` | a list of column entries |  |  |  |
| `board › groups[] › groups[]` | a list of group entries |  |  | `board.nested-too-deep` |
| `board › groups[] › interactions` | a list of non-blank strings |  |  | `board.interactions-invalid` |
| `board › groups[] › lanes[]` | a list of lane entries |  |  |  |
| `board › groups[] › name` | a non-blank string | yes |  | `board.invalid-group` |
| `board › groups[] › status-category` | one of to-do, in-progress, done, waiting, assess |  |  | `board.invalid-status-category` |
| `board › groups[] › tags` | a list of non-blank strings |  |  |  |

### Retired keys

Still recognized so that older files keep their meaning; write the replacement.

| Path | Retired since | Write instead | What a reader does |
|---|---|---|---|
| `board › board` | before format 1.0.0 | title | error |
| `board › focus-fit` | before format 1.0.0 |  | ignored |
| `board › focus_fit` | before format 1.0.0 |  | ignored |
| `board › labels` | before format 1.0.0 | tags | ignored |
| `board › policy` | before format 1.0.0 | agreements | ignored |
| `board › refs` | before format 1.0.0 | agreements | ignored |
| `board › columns[] › check` | format 1.12.0 | agreements | read |
| `board › columns[] › labels` | before format 1.0.0 | tags | ignored |
| `board › columns[] › policy` | before format 1.0.0 | agreements | ignored |
| `board › columns[] › refs` | before format 1.0.0 | agreements | ignored |
| `board › columns[] › statuses` | never in a released format |  | ignored |
| `board › columns[] › split › of[] › policy` | before format 1.0.0 | agreements | ignored |
| `board › columns[] › split › of[] › refs` | before format 1.0.0 | agreements | ignored |
| `board › columns[] › split › of[] › status` | before format 1.0.0 | status-category | ignored |
| `board › lanes[] › labels` | before format 1.0.0 | tags | ignored |
| `board › lanes[] › policy` | before format 1.0.0 | agreements | ignored |
| `board › lanes[] › refs` | before format 1.0.0 | agreements | ignored |
| `board › groups[] › labels` | before format 1.0.0 | tags | ignored |
| `board › groups[] › policy` | before format 1.0.0 | agreements | ignored |
| `board › groups[] › refs` | before format 1.0.0 | agreements | ignored |

### Locator paths

What a locator may name after `#<tag>:<id-or-title>` in this fence ([conventions](../conventions.md#relationship-fields) › Which fence, which heading); a trailing `::before` · `::in` · `::after` may follow (bare = `::in`). `group+` stands for one or more nested groups, outer to inner.

| Path | Segments | Addresses |
|---|---|---|
| `col:<column>` | `col` | A column of the board. |
| `col:<column>/split:<section>` | `col`, `split` | A split section of a column. |
| `group:<group>/col:<column>` | `group+`, `col` | A column through its group path (one or more nested groups, outer to inner). |
| `group:<group>` | `group` | A group band of the board. |
| `lane:<lane>` | `lane` | A lane of the board. |
| `lane:<lane>/col:<column>` | `lane`, `col` | The cell where a lane and a column cross. |
| `lane:<lane>/col:<column>/split:<section>` | `lane`, `col`, `split` | A split section of a lane-local column. |
| `lane:<lane>/group:<group>` | `lane`, `group` | A group band inside a lane. |
| `lane:<lane>/group:<group>/col:<column>` | `lane`, `group+`, `col` | A lane cell through its group path inside the lane. |
| `group:<group>/lane:<lane>` | `group`, `lane` | A lane that sits inside a group. |
| `group:<group>/lane:<lane>/col:<column>` | `group`, `lane`, `col` | A cell of a lane that sits inside a group. |
| `group:<group>/lane:<lane>/col:<column>/split:<section>` | `group`, `lane`, `col`, `split` | A split section of a lane-local column of a lane inside a group. |
| `group:<group>/lane:<lane>/group:<group>` | `group`, `lane`, `group` | A group band inside a lane that sits inside a group. |
| `group:<group>/lane:<lane>/group:<group>/col:<column>` | `group`, `lane`, `group+`, `col` | A cell of a lane inside a group, through the lane-local group path. |

### Diagnostic codes

The codes are part of the format; their wording is not.

| Code | Severity | When |
|---|---|---|
| `board.syntax-error` | error | The text is not one valid YAML document (syntax error, duplicate key, several documents, a `!!` tag); the board is empty. |
| `board.internal-error` | error | An unexpected failure inside the parser; the board is empty. |
| `board.retired-key` | error | The root mapping has the retired key `board`. |
| `board.retired-check` | info | A column has the retired key `check`. |
| `board.invalid-flightlevel` | warning | `flightlevel` is set but not FL1, FL2 or FL3. |
| `board.invalid-status-category` | warning | `status-category` is set outside the closed set. |
| `board.invalid-wip` | warning | `wip` is neither a number nor a list of two numbers. |
| `board.invalid-column` | warning | A column entry is a blank string, not a string or mapping, or has no usable `name`. |
| `board.invalid-lane` | warning | A lane entry is a blank string, not a string or mapping, or has no usable `name`. |
| `board.unknown-lane-type` | warning | Lane `type` is a string outside named, assignee, expedite. |
| `board.invalid-split` | warning | `split` is not a mapping, a section is blank, of the wrong type or nameless, or `direction` is unknown. |
| `board.invalid-group` | warning | A group entry is not a mapping or has no usable `name`. |
| `board.nested-too-deep` | warning | Groups nest deeper than 3; the deeper group is skipped. |
| `board.invalid-wip-range` | warning | A wip is not an integer >= 0, or min > max, or `[0, 0]`. |
| `board.lane-wip-on-non-named` | warning | A lane of type assignee or expedite has a wip. |
| `board.empty-board` | info | The board has a title but no columns and no lanes. |
| `board.flightlevel-unknown` | warning | The AST flight level is not FL1 to FL3 (the parser already drops those). |
| `board.timebox-in-past` | warning | `timebox` is an absolute date before now. |
| `board.agreements-invalid` | warning | `agreements` is blank, has a blank or non-string entry, or has the wrong type (the parser already cleans these). |
| `board.interactions-invalid` | warning | `interactions` is not a list or has a blank or non-string entry (the parser already cleans these). |
| `board.label-typo-suspect` | info | A `status-category` value is one edit away from a root `tags` entry. |
| `board.unresolved-ref` | warning | A wikilink agreement does not resolve in the organization. |
| `board.note-ambiguous` | info | A wikilink resolves to a plain note whose name several notes share. |
| `board.change-entity-in-agreements` | warning | A wikilink agreement resolves to a change entity (signal, insight, driver, proposal, decision record). |
| `board.unresolved-position-ref` | warning | A position ref from elsewhere in the organization points at a place on this board that does not exist. |
| `board.ambiguous-position-ref` | warning | A position ref from elsewhere in the organization matches more than one place on this board. |
| `board.note-orphan` | warning | A note's `on` locator resolves to no place, or to more than one. |
| `board.nested-group-too-deep` | info | A column's group path has more than 3 levels. |

<!-- end of generated part -->

## Conformance

`board/conformance/valid/` holds boards that are correct; each passes the schema and yields
no diagnostic. `board/conformance/invalid/` holds boards that are not; each has a
`.expected.json` with the exact codes a reader reports without looking at the rest of the
organization. `board/conformance/manifest.json` says for each case whether the schema alone
already rejects it (`schema: fail`) or whether only a reader can tell (`schema: pass`, such
as a range whose minimum is above its maximum).
