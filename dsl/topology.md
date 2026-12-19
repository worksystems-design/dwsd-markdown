# Topology DSL (`dwsd.topology`)

A topology is an inferred **flight-level context map**: the work systems around an entity, drawn from the organization's relationships (`contributes-to`, flight levels). It may appear in any entity's body or stand alone. With `mode: declared` or `mixed` it can also carry work systems of its own, as a sketch.

**Normative.** This page, [`topology/topology.schema.json`](topology/topology.schema.json) and the
cases in [`topology/conformance/`](topology/conformance/) define the structure. The tables
below are generated from [`topology/topology.keys.json`](topology/topology.keys.json); edit the key
list, not the tables. What a renderer draws is not part of it.

## The fence

- Tag `dwsd.topology`; also read: `dwsd-topology`, `wsd.topology`, `wsd-topology`, without regard to case. Write `dwsd.topology`. In a file of its
  own the extension is `.dwsd-topology`.
- The block is one YAML mapping. A key it does not know is ignored.

## Correct and tolerant

The schema says what a correct block is; a reader stays tolerant and never refuses the
file. Where today's reference reader is more lenient than the schema without saying so,
[`topology/topology.parser-lags.json`](topology/topology.parser-lags.json) lists it.

## Structure

<!-- generated from topology.keys.json — do not edit by hand -->

### Keys

| Path | Form | Required | Aliases | Codes |
|---|---|---|---|---|
| `topology › around` | a quoted "[[wikilink]]", or self |  |  | `topology.invalid-focus`, `topology.unresolved-focus`, `topology.tolerated-value` |
| `topology › contributes-to[]` | a list of edge entries |  | `contributes_to` | `topology.invalid-edge`, `topology.duplicate-edge`, `topology.downward-contribution`, `topology.tolerated-value` |
| `topology › mode` | one of infer, declared, mixed |  |  | `topology.unknown-mode`, `topology.tolerated-value` |
| `topology › notes[]` | a list of note entries |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › radius` | an integer >= 0, inf, or a mapping (radius) |  |  | `topology.unsupported-radius`, `topology.tolerated-value` |
| `topology › tags` | a list of non-blank strings |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › title` | a non-blank string |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › work-systems[]` | a list of workSystem entries |  | `work_systems` | `topology.invalid-work-system`, `topology.tolerated-value` |
| `topology › radius › down` | an integer >= 0, or inf |  |  | `topology.unsupported-radius`, `topology.tolerated-value` |
| `topology › radius › lateral` | an integer >= 0, or inf |  |  | `topology.unsupported-radius`, `topology.tolerated-value` |
| `topology › radius › up` | an integer >= 0, or inf |  |  | `topology.unsupported-radius`, `topology.tolerated-value` |
| `topology › notes[] › author` | a non-blank string |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › notes[] › on` | a non-blank position locator string | yes |  | `topology.note-orphan`, `topology.invalid-value` |
| `topology › notes[] › resolved` | true or false |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › notes[] › text` | a string |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › work-systems[] › anchors` | a mapping (anchors) |  |  | `topology.invalid-anchors`, `topology.tolerated-value` |
| `topology › work-systems[] › delta` | one of add, change, remove |  |  | `topology.unknown-delta`, `topology.tolerated-value` |
| `topology › work-systems[] › flightlevel` | one of 1, 2, 3 |  |  | `topology.invalid-flightlevel`, `topology.fl-mismatch`, `topology.downward-contribution`, `topology.tolerated-value` |
| `topology › work-systems[] › name` | a non-blank string | yes |  | `topology.invalid-work-system` |
| `topology › work-systems[] › tags` | a list of non-blank strings |  |  | `topology.invalid-value`, `topology.tolerated-value` |
| `topology › contributes-to[] › delta` | one of add, change, remove |  |  | `topology.unknown-delta`, `topology.tolerated-value` |
| `topology › contributes-to[] › from` | a non-blank string | yes |  | `topology.invalid-edge`, `topology.duplicate-edge`, `topology.downward-contribution` |
| `topology › contributes-to[] › to` | a non-blank string | yes |  | `topology.invalid-edge`, `topology.duplicate-edge`, `topology.downward-contribution` |

### Retired keys

Still recognized so that older files keep their meaning; write the replacement.

| Path | Retired since | Write instead | What a reader does |
|---|---|---|---|
| `topology › focus` | before format 1.0.0 | around | read |

### Locator paths

None: a locator names the fence as a whole.

### Diagnostic codes

The codes are part of the format; their wording is not.

| Code | Severity | When |
|---|---|---|
| `parse.syntax-error` | error | The text is not one valid YAML document (syntax error, duplicate key, several documents, a `!!` tag); the topology reads as empty. |
| `parse.internal-error` | error | An unexpected failure inside the parser; the topology reads as empty. |
| `topology.unknown-mode` | warning | `mode` is not one of infer, declared, mixed (a string outside the set, a number, a list); read as infer. |
| `topology.around-and-focus` | warning | Both `around` and `focus` are set; `around` wins. |
| `topology.invalid-focus` | warning | `around` (or `focus`) is neither `self` nor a `"[[wikilink]]"`; the view has no written center. |
| `topology.unsupported-radius` | warning | `radius` (or one of its axes) is negative (clamped to 0), a fraction (floored), or a string other than `inf`, a boolean or a list (read as 1). The validator gives the same code as an info for `lateral` above 1. |
| `topology.invalid-work-system` | warning | `work-systems` is not a list (ignored), or an entry is not a mapping or has no non-blank string `name` (skipped). |
| `topology.invalid-flightlevel` | warning | A work system's `flightlevel` is not 1, 2 or 3; it is omitted. |
| `topology.unknown-delta` | warning | A work system's or a line's `delta` is not add, change or remove; it is omitted. |
| `topology.invalid-anchors` | warning | A work system's `anchors` is not a mapping (ignored), a value in it is not a list (skipped), or a name is not a non-blank string (dropped). |
| `topology.invalid-edge` | warning | `contributes-to` is not a list (ignored), or an entry is not a mapping or its `from` or `to` is not a non-blank string (skipped). |
| `topology.invalid-value` | warning | A value of the wrong type or shape is ignored or read as its default: `title` not a non-blank string, `tags` not a list of non-blank strings, `notes` not a list, a note entry not a mapping or without a non-blank `on` (dropped), a note's `text`, `resolved` or `author` of the wrong type. |
| `topology.tolerated-value` | info | A value is not the intended form but reads as meant: a key with no value (`null`, read as absent or its default), an empty list item, a single string for `tags`, whitespace around `self`, `inf` with whitespace or capitals. |
| `topology.retired-focus` | info | The fence has a top-level `focus` and no `around`. |
| `topology.unresolved-focus` | warning | The written center (or, in `mode: infer`, the containing file) is neither a work system of the organization nor one the fence lists. |
| `topology.fl-mismatch` | info | A listed work system's `flightlevel` differs from its file's; the fence wins. |
| `topology.duplicate-edge` | info | The same `from` → `to` line is listed twice; the second is not drawn. |
| `topology.downward-contribution` | warning | A line ends on a lower flight level than it starts (both levels known). |
| `topology.note-orphan` | warning | A note's `on` names no work system that is drawn. |

<!-- end of generated part -->
