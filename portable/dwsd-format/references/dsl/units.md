# Units DSL (`dwsd.units`)

The units view is the **unit structure**: every `unit` (work systems included) nested by its first `member-of`, as nested boxes or a tree, each box wearing its `unit-type` values. It is inferred from the files; the block says where to center, how far to reach, the layout and the shape.

**Normative.** This page, [`units/units.schema.json`](units/units.schema.json) and the
cases in [`units/conformance/`](units/conformance/) define the structure. The tables
below are generated from [`units/units.keys.json`](units/units.keys.json); edit the key
list, not the tables. What a renderer draws is not part of it.

## The fence

- Tag `dwsd.units`; also read: `dwsd-units`, `wsd.units`, `wsd-units`, without regard to case. Write `dwsd.units`. In a file of its
  own the extension is `.dwsd-units`.
- The block is one YAML mapping. A key it does not know is ignored.

## Correct and tolerant

The schema says what a correct block is; a reader stays tolerant and never refuses the
file. Where today's reference reader is more lenient than the schema without saying so,
[`units/units.parser-lags.json`](units/units.parser-lags.json) lists it.

## Structure

<!-- generated from units.keys.json — do not edit by hand -->

### Keys

| Path | Form | Required | Aliases | Codes |
|---|---|---|---|---|
| `units › around` | a quoted "[[wikilink]]", or self |  |  | `units.invalid-focus`, `units.unresolved-focus` |
| `units › layout` | one of tree, nested |  |  | `units.unknown-layout` |
| `units › member-of[]` | a list of edge entries |  | `member_of` | `units.invalid-edge`, `units.duplicate-edge`, `units.cycle`, `units.multiple-parents` |
| `units › mode` | one of infer, declared, mixed |  |  | `units.unknown-mode` |
| `units › notes[]` | a list of note entries |  |  |  |
| `units › radius` | an integer >= 0, inf, or a mapping (radius) |  |  | `units.unsupported-radius` |
| `units › shape` | one of box, circle |  |  | `units.unknown-shape` |
| `units › tags` | a list of non-blank strings |  |  |  |
| `units › title` | a non-blank string |  |  |  |
| `units › units[]` | a list of unit entries |  |  | `units.invalid-unit` |
| `units › radius › down` | an integer >= 0, or inf |  |  | `units.unsupported-radius` |
| `units › radius › lateral` | an integer >= 0, or inf |  |  | `units.unsupported-radius` |
| `units › radius › up` | an integer >= 0, or inf |  |  | `units.unsupported-radius` |
| `units › notes[] › author` | a non-blank string |  |  |  |
| `units › notes[] › on` | a non-blank position locator string | yes |  | `units.note-orphan` |
| `units › notes[] › resolved` | true or false |  |  |  |
| `units › notes[] › text` | a string |  |  |  |
| `units › units[] › anchors` | a mapping (anchors) |  |  | `units.invalid-anchors` |
| `units › units[] › delta` | one of add, change, remove |  |  | `units.unknown-delta` |
| `units › units[] › name` | a non-blank string | yes |  | `units.invalid-unit` |
| `units › units[] › tags` | a list of non-blank strings |  |  |  |
| `units › units[] › unit-type` | a non-blank string or a list of non-blank strings |  | `unit_type` |  |
| `units › member-of[] › delta` | one of add, change, remove |  |  | `units.unknown-delta` |
| `units › member-of[] › from` | a non-blank string | yes |  | `units.invalid-edge` |
| `units › member-of[] › to` | a non-blank string | yes |  | `units.invalid-edge` |

### Retired keys

Still recognized so that older files keep their meaning; write the replacement.

| Path | Retired since | Write instead | What a reader does |
|---|---|---|---|
| `units › focus` | before format 1.0.0 | around | read |

### Diagnostic codes

The codes are part of the format; their wording is not.

| Code | Severity | When |
|---|---|---|
| `parse.syntax-error` | error | The text is not one valid YAML document (syntax error, duplicate key, several documents, a `!!` tag); the whole structure is shown. |
| `parse.internal-error` | error | An unexpected failure inside the parser; the whole structure is shown. |
| `units.unknown-mode` | warning | `mode` is a string outside infer, declared, mixed; the view reads `infer`. |
| `units.unknown-layout` | warning | `layout` is outside tree, nested; the view reads `nested`. |
| `units.unknown-shape` | warning | `shape` is outside box, circle; the units are drawn as boxes. |
| `units.invalid-focus` | warning | `around` (or `focus`) is neither `self` nor a `"[[Name]]"`. |
| `units.around-and-focus` | warning | Both `around` and `focus` are set; `around` wins. |
| `units.unsupported-radius` | warning | `radius` (or one of its directions) is neither a number nor `inf`, or is negative (clamped to 0). |
| `units.invalid-unit` | warning | A `units` entry is not a mapping or has no non-blank string `name`; it is dropped. |
| `units.invalid-anchors` | warning | A unit's `anchors` is not a mapping; it is ignored. |
| `units.invalid-edge` | warning | A `member-of` entry is not a mapping, or its `from` or `to` is not a string; it is dropped. |
| `units.unknown-delta` | warning | A unit's or an edge's `delta` is not add, change or remove; the item is kept without a delta. |
| `units.retired-focus` | info | The fence has a top-level `focus` and no `around`. |
| `units.unresolved-focus` | warning | With `mode: declared`, the center names no declared unit (with the organization: no unit at all, outside `mode: infer`). |
| `units.duplicate-edge` | info | The same `member-of` edge (from, to) is listed twice; the second is ignored. |
| `units.cycle` | warning | A `member-of` edge closes a containment cycle (or points at its own unit); it is not drawn. |
| `units.multiple-parents` | info | A unit is a member of several units; the first parent in document order is kept. |
| `units.note-orphan` | warning | With `mode: declared`, a note's `on` names no drawn unit (with the organization: in every mode). |

<!-- end of generated part -->
