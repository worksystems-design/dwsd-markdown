# Org chart DSL (`dwsd.orgchart`)

An org chart is the **line organization**: every `individual` and its `reports-to` chain, drawn top-down. It is inferred from the files; the block only says where to center (`around`), how far to reach (`radius`) and which notes to pin on a box.

**Normative.** This page, [`orgchart/orgchart.schema.json`](orgchart/orgchart.schema.json) and the
cases in [`orgchart/conformance/`](orgchart/conformance/) define the structure. The tables
below are generated from [`orgchart/orgchart.keys.json`](orgchart/orgchart.keys.json); edit the key
list, not the tables. What a renderer draws is not part of it.

## The fence

- Tag `dwsd.orgchart`; also read: `dwsd-orgchart`, `wsd.orgchart`, `wsd-orgchart`, without regard to case. Write `dwsd.orgchart`. In a file of its
  own the extension is `.dwsd-orgchart`.
- The block is one YAML mapping. A key it does not know is ignored.

## Correct and tolerant

The schema says what a correct block is; a reader stays tolerant and never refuses the
file. Where today's reference reader is more lenient than the schema without saying so,
[`orgchart/orgchart.parser-lags.json`](orgchart/orgchart.parser-lags.json) lists it.

## Structure

<!-- generated from orgchart.keys.json — do not edit by hand -->

### Keys

| Path | Form | Required | Aliases | Codes |
|---|---|---|---|---|
| `orgchart › around` | a quoted "[[wikilink]]", or self |  |  | `orgchart.invalid-focus`, `orgchart.unresolved-focus` |
| `orgchart › individuals[]` | a list of individual entries |  |  | `orgchart.invalid-individual` |
| `orgchart › mode` | one of infer, declared, mixed |  |  | `orgchart.unknown-mode` |
| `orgchart › notes[]` | a list of note entries |  |  |  |
| `orgchart › radius` | an integer >= 0, inf, or a mapping (radius) |  |  | `orgchart.unsupported-radius` |
| `orgchart › reports-to[]` | a list of edge entries |  | `reports_to` | `orgchart.invalid-edge`, `orgchart.duplicate-edge`, `orgchart.cycle`, `orgchart.multiple-managers` |
| `orgchart › tags` | a list of non-blank strings |  |  |  |
| `orgchart › title` | a non-blank string |  |  |  |
| `orgchart › radius › down` | an integer >= 0, or inf |  |  | `orgchart.unsupported-radius` |
| `orgchart › radius › lateral` | an integer >= 0, or inf |  |  | `orgchart.unsupported-radius` |
| `orgchart › radius › up` | an integer >= 0, or inf |  |  | `orgchart.unsupported-radius` |
| `orgchart › individuals[] › anchors` | a mapping (anchors) |  |  | `orgchart.invalid-anchors` |
| `orgchart › individuals[] › delta` | one of add, change, remove |  |  | `orgchart.unknown-delta` |
| `orgchart › individuals[] › name` | a non-blank string, not written as a [[wikilink]] | yes |  | `orgchart.invalid-individual` |
| `orgchart › individuals[] › role` | a non-blank string |  |  |  |
| `orgchart › individuals[] › tags` | a list of non-blank strings |  |  |  |
| `orgchart › reports-to[] › delta` | one of add, change, remove |  |  | `orgchart.unknown-delta` |
| `orgchart › reports-to[] › from` | a non-blank string, not written as a [[wikilink]] | yes |  | `orgchart.invalid-edge` |
| `orgchart › reports-to[] › to` | a non-blank string, not written as a [[wikilink]] | yes |  | `orgchart.invalid-edge` |
| `orgchart › notes[] › author` | a non-blank string |  |  |  |
| `orgchart › notes[] › on` | a non-blank position locator string | yes |  | `orgchart.note-orphan` |
| `orgchart › notes[] › resolved` | true or false |  |  |  |
| `orgchart › notes[] › text` | a string |  |  |  |

### Retired keys

Still recognized so that older files keep their meaning; write the replacement.

| Path | Retired since | Write instead | What a reader does |
|---|---|---|---|
| `orgchart › focus` | before format 1.0.0 | around | read |

### Diagnostic codes

The codes are part of the format; their wording is not.

| Code | Severity | When |
|---|---|---|
| `parse.syntax-error` | error | The text is not one valid YAML document (syntax error, duplicate key, several documents, a `!!` tag); the whole organization is drawn. |
| `parse.internal-error` | error | An unexpected failure inside the parser; the whole organization is drawn. |
| `orgchart.unknown-mode` | warning | `mode` is a string outside infer, declared, mixed; read as infer. |
| `orgchart.invalid-focus` | warning | `around` (or `focus`) is neither `self` nor a `"[[Name]]"`. |
| `orgchart.around-and-focus` | warning | Both `around` and `focus` are set; `around` wins. |
| `orgchart.unsupported-radius` | warning | `radius` or one of its directions is a string other than `inf` (read as 1), or a negative number (clamped to 0). |
| `orgchart.invalid-individual` | warning | An `individuals` entry is not a mapping or has no non-blank string `name`; it is skipped. |
| `orgchart.unknown-delta` | warning | A person's or a reporting line's `delta` is not add, change or remove; it is omitted. |
| `orgchart.invalid-anchors` | warning | A person's `anchors` is not a mapping; it is ignored. |
| `orgchart.invalid-edge` | warning | A `reports-to` entry is not a mapping or lacks a string `from` or `to`; it is skipped. |
| `orgchart.retired-focus` | info | The fence has a top-level `focus` and no `around`. |
| `orgchart.unresolved-focus` | warning | The `"[[Name]]"` center is neither an individual of the organization nor one the fence lists (without the organization: checked only outside `mode: infer`). |
| `orgchart.duplicate-edge` | info | The same reporting line (from, to) is listed twice; the second is ignored. |
| `orgchart.cycle` | warning | A reporting line closes a cycle (or points at its own report) and is not drawn. |
| `orgchart.multiple-managers` | info | A drawn person reports to several managers; the first manager by name is kept. |
| `orgchart.note-orphan` | warning | A note's `on` names no drawn person. |
| `orgchart.for-domain-names-individual` | info | An entity file's `for-domain` names a drawn person; a person is no domain, so the entity lands nowhere. |

<!-- end of generated part -->
