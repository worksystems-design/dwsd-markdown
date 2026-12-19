# Change trail DSL (`dwsd.change-trail`)

A change trail shows the organization's change entities as one network, left to right —
signal → insight → driver → proposal → decision record → agreement — and where each
agreement lands. By default it is **inferred** from the organization's files; it can also
carry entries of its own, as a sketch (`mode: mixed` or `declared`). The meaning of the
picture is described in [conventions](../conventions.md) › Embedded DSL fences.

**Normative.** This page, [`change-trail/change-trail.schema.json`](change-trail/change-trail.schema.json)
and the cases in [`change-trail/conformance/`](change-trail/conformance/) define the
structure. The tables below are generated from
[`change-trail/change-trail.keys.json`](change-trail/change-trail.keys.json).

## The fence

- Tag `dwsd.change-trail`; also read: `dwsd-change-trail`, `wsd.change-trail`,
  `wsd-change-trail`, without regard to case. Write `dwsd.change-trail`. A trail in a file of
  its own has the extension `.dwsd-change-trail`.
- The block is one YAML mapping; an empty block is the whole trail. A syntax error is
  reported as `parse.syntax-error`.
- Unlike the board, a key the change trail does not know is **reported** (a warning), not
  silently ignored. It has no `title:` or `tags:`.

## Correct and tolerant

The schema says what a correct block is; a reader stays tolerant and never refuses the
file. Where today's reference reader is more lenient than the schema without saying so,
[`change-trail/change-trail.parser-lags.json`](change-trail/change-trail.parser-lags.json)
lists it.

## Structure

<!-- generated from change-trail.keys.json — do not edit by hand -->

### Keys

| Path | Form | Required | Aliases | Codes |
|---|---|---|---|---|
| `change-trail › around` | a quoted "[[wikilink]]", or self |  |  | `change-trail.invalid-focus`, `change-trail.unresolved-focus`, `change-trail.tolerated-value` |
| `change-trail › entries[]` | a list of inline entries |  |  | `change-trail.invalid-entry`, `change-trail.entries-ignored`, `change-trail.duplicate-entry`, `change-trail.tolerated-value` |
| `change-trail › mode` | one of infer, declared, mixed |  |  | `change-trail.unknown-mode`, `change-trail.tolerated-value` |
| `change-trail › radius` | an integer >= 0, or inf |  |  | `change-trail.unsupported-radius`, `change-trail.tolerated-value` |
| `change-trail › show` | one of all, open, recent |  |  | `change-trail.unknown-show`, `change-trail.tolerated-value` |
| `change-trail › entries[] › agreement-of` | a quoted "[[wikilink]]" or a list of them |  |  | `change-trail.bare-link-unresolved`, `change-trail.invalid-value`, `change-trail.tolerated-value` |
| `change-trail › entries[] › created_at` | a date YYYY-MM-DD |  |  | `change-trail.invalid-value`, `change-trail.tolerated-value` |
| `change-trail › entries[] › delta` | one of add, remove |  |  | `change-trail.unknown-delta`, `change-trail.tolerated-value` |
| `change-trail › entries[] › derived-from` | a non-blank string or a list of non-blank strings |  |  | `change-trail.bare-link-unresolved`, `change-trail.unresolved-derived-from`, `change-trail.invalid-value`, `change-trail.tolerated-value` |
| `change-trail › entries[] › for-domain` | a quoted "[[wikilink]]" or a list of them |  |  | `change-trail.bare-link-unresolved`, `change-trail.invalid-value`, `change-trail.tolerated-value` |
| `change-trail › entries[] › name` | a non-blank string, not written as a [[wikilink]] | yes |  | `change-trail.invalid-entry`, `change-trail.duplicate-entry` |
| `change-trail › entries[] › observes` | a non-blank string or a list of non-blank strings |  |  | `change-trail.bare-link-unresolved`, `change-trail.invalid-value`, `change-trail.tolerated-value` |
| `change-trail › entries[] › status` | a non-blank string |  |  | `change-trail.invalid-value`, `change-trail.tolerated-value` |
| `change-trail › entries[] › type` | one of signal, insight, driver, proposal, organizational-decision-record, agreement | yes |  | `change-trail.unknown-type`, `change-trail.tolerated-value` |
| `change-trail › entries[] (reference) › delta` | one of add, remove |  |  | `change-trail.unknown-delta`, `change-trail.tolerated-value` |
| `change-trail › entries[] (reference) › name` | a quoted "[[wikilink]]" | yes |  | `change-trail.duplicate-entry`, `change-trail.invalid-entry`, `change-trail.tolerated-value` |

### Retired keys

Still recognized so that older files keep their meaning; write the replacement.

| Path | Retired since | Write instead | What a reader does |
|---|---|---|---|
| `change-trail › focus` | before format 1.0.0 | around | read |
| `change-trail › entries[] › stage` | before format 1.0.0 | type | error |

### Locator paths

None: a locator names the fence as a whole.

### Diagnostic codes

The codes are part of the format; their wording is not.

| Code | Severity | When |
|---|---|---|
| `parse.syntax-error` | error | The text is not one valid YAML document (syntax error, duplicate key, several documents, a `!!` tag); the whole trail is shown. |
| `parse.internal-error` | error | An unexpected failure inside the parser; the whole trail is shown. |
| `change-trail.not-a-mapping` | warning | The fence body is a scalar or a list. |
| `change-trail.unknown-key` | warning | A top-level key other than around, focus, show, radius, mode, entries. |
| `change-trail.invalid-focus` | warning | `around` (or `focus`) is not a usable center (no center), or is a bare name or a `"[[Name]]#locator"` (read as the center it names). |
| `change-trail.around-and-focus` | warning | Both `around` and `focus` are set; `around` wins. |
| `change-trail.unknown-show` | warning | `show` is outside all, open, recent. |
| `change-trail.unsupported-radius` | warning | `radius` is neither a number nor `inf`, is negative (clamped to 0) or a fraction (floored). |
| `change-trail.unknown-mode` | warning | `mode` is outside infer, declared, mixed. |
| `change-trail.entries-ignored` | warning | `entries` has a valid item while the mode is infer. |
| `change-trail.invalid-entry` | warning | `entries` is not a list, an item is neither a mapping nor a `"[[Name]]"` string, has no usable `name`, or an inline entry has an unknown key; or an item or reference `name` is written `"[[Name]]#locator"` or with other text after the link (read as the link). |
| `change-trail.reference-key` | warning | A reference carries a key other than `name` and `delta`. |
| `change-trail.retired-stage-key` | warning | An inline entry has the retired key `stage`. |
| `change-trail.unknown-type` | warning | An inline entry's `type` is missing, not a string or outside the set; the item is dropped. |
| `change-trail.duplicate-entry` | warning | A name is listed a second time (inline or as a reference); the second is ignored. |
| `change-trail.unknown-delta` | warning | `delta` is not add or remove; the item is kept without a delta. |
| `change-trail.bare-link-unresolved` | warning | `for-domain` / `agreement-of` is written without brackets, or a bare `derived-from` / `observes` name names no inline entry of the fence. |
| `change-trail.invalid-value` | warning | An inline entry's value of the wrong type or shape, ignored or kept as written: a `derived-from` / `observes` / `for-domain` / `agreement-of` that is blank, not a string or list, or has an item that is not a non-blank string (dropped); a `status` that is not a string (a number or boolean kept as its text) or blank; a `created_at` that is not a date `YYYY-MM-DD` (kept as written) or blank. |
| `change-trail.tolerated-value` | info | A value is not the intended form but reads as meant: a key with no value (`null`, read as absent or its default), an empty list item, `show` / `mode` / `type` / `delta` with capitals or whitespace, `self` in capitals, `inf` with capitals or whitespace, whitespace around a link or a date, YAML's nested-list reading of an unquoted `[[Name]]`. |
| `change-trail.retired-focus` | info | The fence has a top-level `focus` and no `around`. |
| `change-trail.unresolved-focus` | warning | The center is not on the trail, or `around: self` sits outside an entity's own file. |
| `change-trail.inline-file-exists` | warning | With `mode: mixed`, an inline entry has the name of a file; the file is drawn. |
| `change-trail.unresolved-reference` | warning | A reference (without `delta: remove`) names nothing on the trail. |
| `change-trail.remove-unknown` | warning | A reference with `delta: remove` names nothing on the trail. |
| `change-trail.unresolved-derived-from` | warning | A `"[[Name]]"` in an inline entry's `derived-from` resolves to no file on the trail. |

<!-- end of generated part -->
