# Flight route DSL (`dwsd.flightroute`)

A flight route shows how one item type flows through bands (flight levels or other bands) and stages: the path of an item, what triggers it, and which board shows each band. It sits in the body of a [`flight-route`](../types/flight-route.md) file, which says what the route is for; this page defines the block.

**Normative.** This page, [`route/route.schema.json`](route/route.schema.json) and the
cases in [`route/conformance/`](route/conformance/) define the structure. The tables
below are generated from [`route/route.keys.json`](route/route.keys.json); edit the key
list, not the tables. What a renderer draws is not part of it.

## The fence

- Tag `dwsd.flightroute`; also read: `dwsd-flightroute`, `wsd.flightroute`, `wsd-flightroute`, without regard to case. Write `dwsd.flightroute`. In a file of its
  own the extension is `.dwsd-flightroute`.
- The block is one YAML mapping. The top-level keys are a closed set: the schema does not allow others. A reader ignores an unknown key.

## Correct and tolerant

The schema says what a correct block is; a reader stays tolerant and never refuses the
file. Where today's reference reader is more lenient than the schema without saying so,
[`route/route.parser-lags.json`](route/route.parser-lags.json) lists it.

## Structure

<!-- generated from route.keys.json — do not edit by hand -->

### Keys

| Path | Form | Required | Aliases | Codes |
|---|---|---|---|---|
| `route › at-stages[]` | a list of at-stage entries |  |  | `route.invalid-at-stages`, `route.unknown-stage`, `route.duplicate-stage`, `route.unresolved-at-stage-ref`, `route.tolerated-value` |
| `route › bands[]` | a list of band entries |  |  | `route.invalid-band`, `route.tolerated-value` |
| `route › bound-to[]` | a list of binding entries |  | `boundTo` | `route.invalid-bound-to`, `route.flow-not-subset-path`, `route.stage-name-spelling`, `route.unresolved-board-ref`, `route.tolerated-value` |
| `route › for` | a non-blank string |  |  | `route.invalid-for`, `route.unresolved-item-type-ref`, `route.item-type-ref-kind`, `route.tolerated-value` |
| `route › for-domain` | a quoted "[[wikilink]]" or a list of them |  | `for_domain` | `route.invalid-for-domain`, `route.unresolved-domain-ref`, `route.tolerated-value` |
| `route › notes[]` | a list of note entries |  |  | `route.invalid-value`, `route.tolerated-value` |
| `route › path[]` | a list of edge entries |  |  | `route.invalid-edge`, `route.edge-band-constraint`, `route.ambiguous-stage-name`, `route.tolerated-value` |
| `route › tags` | a list of non-blank strings |  |  | `route.invalid-value`, `route.tolerated-value` |
| `route › title` | a non-blank string |  |  | `route.invalid-value`, `route.tolerated-value` |
| `route › triggers[]` | a list of trigger entries |  |  | `route.invalid-trigger`, `route.tolerated-value` |
| `route › bands[] › fl` | a flight level 1, 2 or 3, or a span of two or three of them, e.g. [2, 3] |  |  | `route.invalid-band`, `route.invalid-band-fl`, `route.tolerated-value` |
| `route › bands[] › name` | a non-blank string | yes |  | `route.invalid-band` |
| `route › triggers[] › generates` | a non-blank string or a list of non-blank strings |  |  | `route.invalid-trigger`, `route.tolerated-value` |
| `route › triggers[] › name` | a non-blank string | yes |  | `route.invalid-trigger` |
| `route › path[] › from` | a non-blank string | yes |  | `route.invalid-edge`, `route.tolerated-value` |
| `route › path[] › kind` | one of generate, copy, feedback, delivery | yes |  | `route.invalid-edge` |
| `route › path[] › to` | a non-blank string | yes |  | `route.invalid-edge`, `route.tolerated-value` |
| `route › bound-to[] › band` | a non-blank string | yes |  | `route.invalid-bound-to`, `route.flow-not-subset-path` |
| `route › bound-to[] › boards[]` | a list of board entries |  |  | `route.invalid-bound-to`, `route.tolerated-value` |
| `route › bound-to[] › boards[] › board` | a quoted "[[wikilink]]" | yes |  | `route.invalid-bound-to`, `route.unresolved-board-ref`, `route.tolerated-value` |
| `route › bound-to[] › boards[] › stages[]` | a list of pin entries |  |  | `route.invalid-bound-to`, `route.flow-not-subset-path`, `route.stage-name-spelling`, `route.tolerated-value` |
| `route › at-stages[] › agreements` | a non-blank string or a list of non-blank strings |  |  | `route.invalid-at-stages`, `route.unresolved-at-stage-ref`, `route.tolerated-value` |
| `route › at-stages[] › interactions` | a list of non-blank strings |  |  | `route.invalid-at-stages`, `route.unresolved-at-stage-ref`, `route.tolerated-value` |
| `route › at-stages[] › stage` | a non-blank string | yes |  | `route.invalid-at-stages`, `route.unknown-stage`, `route.duplicate-stage`, `route.tolerated-value` |
| `route › notes[] › author` | a non-blank string |  |  | `route.invalid-value`, `route.tolerated-value` |
| `route › notes[] › on` | a non-blank position locator string | yes |  | `route.note-orphan`, `route.stage-name-spelling`, `route.invalid-value` |
| `route › notes[] › resolved` | true or false |  |  | `route.invalid-value`, `route.tolerated-value` |
| `route › notes[] › text` | a string |  |  | `route.invalid-value`, `route.tolerated-value` |

### Retired keys

Still recognized so that older files keep their meaning; write the replacement.

| Path | Retired since | Write instead | What a reader does |
|---|---|---|---|
| `route › fl-bands` | before format 1.0.0 | bands | error |
| `route › fl-path` | before format 1.0.0 | path | error |
| `route › fl-triggers` | before format 1.0.0 | triggers | error |
| `route › flow` | before format 1.0.0 | bound-to | error |
| `route › route` | before format 1.0.0 | title | error |

### Locator paths

What a locator may name after `#<tag>:<id-or-title>` in this fence ([conventions](../conventions.md#relationship-fields) › Which fence, which heading); a trailing `::before` · `::in` · `::after` may follow (bare = `::in`). `group+` stands for one or more nested groups, outer to inner.

| Path | Segments | Addresses |
|---|---|---|
| `stage:<item type> @ <band>` | `stage` | A stage of the route: an item type in a band, spelled as the path writes it. |

### Diagnostic codes

The codes are part of the format; their wording is not.

| Code | Severity | When |
|---|---|---|
| `route.syntax-error` | error | The text is not one valid YAML document (syntax error, duplicate key, several documents, a `!!` tag, an unquoted `[[wikilink]]` inside a line); the route is empty. |
| `route.internal-error` | error | An unexpected failure while reading the YAML; the route is empty. |
| `parse.internal-error` | error | An unexpected failure inside the parser; the route is empty. |
| `preprocessor.unterminated-block-comment` | error | A `/'` block comment is not closed with `'/`; the route is empty. |
| `route.legacy-syntax` | error | The old `route "Name"` header, or a root with a retired key `fl-triggers`, `fl-path`, `fl-bands` or `flow`; the route is empty. |
| `route.retired-key` | error | The root has the retired key `route` (the title is `title`). |
| `route.invalid-for` | warning | `for` is an unquoted `[[wikilink]]` (a nested YAML list), another non-string, or blank; it is not read. |
| `route.invalid-for-domain` | warning | `for-domain` is neither a string nor a list, a list item is not a string, a value is blank (skipped), or a value is not a `[[wikilink]]` (kept). |
| `route.invalid-band` | warning | `bands` is not a list, a band is not a mapping, has no usable `name`, or its `fl` is not a number or a list of numbers. |
| `route.invalid-trigger` | warning | `triggers` is not a list, a trigger is not a mapping, has no usable `name`, or a `generates` target is not a stage. |
| `route.invalid-edge` | warning | `path` is not a list, or a path entry is not a usable hop (no glyph, a side that is not a stage, a missing or unknown `kind`, a sink without delivery); an error for `()` reached without `..>` and for a line with more than one hop. |
| `route.invalid-bound-to` | warning | `bound-to`, a binding's `boards` or a board's `stages` is not a list, a binding is not a mapping or has no usable `band`, a board entry is blank or unusable (skipped) or not a quoted `"[[Board]]"` (kept), or a pinned stage is not a single-key mapping to a non-blank locator. |
| `route.invalid-at-stages` | warning | `at-stages` is not a list, an entry is not a mapping, has an unknown key or no usable `stage`, or an item is not a string or blank. |
| `route.unknown-key` | warning | A top-level key outside the closed set (title, tags, for, for-domain, bands, triggers, path, bound-to, at-stages, notes); it is not read. |
| `route.invalid-value` | warning | A value of the wrong type or shape is ignored or read as its default: `title` not a non-blank string, `tags` not a list of non-blank strings, `notes` not a list, a note entry not a mapping or without a non-blank `on` (dropped), a note's `text`, `resolved` or `author` of the wrong type. |
| `route.tolerated-value` | info | A value is not the intended form but reads as meant: a key with no value (`null`), an empty list item, a single string for `tags` or `interactions`, a stage or edge line in another spacing (`a@B`, `→`), `stage:` or brackets in an `at-stages` stage, a one-level `fl` list, whitespace around a link. |
| `route.unknown-stage` | warning | An `at-stages` entry names a stage no path line or trigger produces. |
| `route.duplicate-stage` | info | Two `at-stages` entries name the same stage; they are merged in order. |
| `route.empty-route` | info | The route has a title but no path and no triggers. |
| `route.invalid-band-fl` | warning | A band's `fl` is not an integer 1 to 3 (or a list of them). |
| `route.flow-not-subset-path` | error | Flow ⊆ Path: a bound band is not in `bands`, or a pinned item type does not live in that band per `path`. |
| `route.edge-band-constraint` | info | A `generate` edge crosses bands, or a `copy` edge stays in one band. |
| `route.ambiguous-stage-name` | warning | One band holds two stages whose names differ only in letter case. |
| `route.stage-name-spelling` | warning | A pinned item type or a note locator names a stage in another letter case than the path. |
| `route.note-orphan` | warning | A note's `on` locator resolves to no stage. |
| `route.unresolved-board-ref` | warning | A bound board does not resolve in the organization. |
| `route.unresolved-domain-ref` | warning | A `for-domain` target does not resolve in the organization. |
| `route.unresolved-item-type-ref` | warning | A wikilink item type (a stage or `for`) does not resolve in the organization. |
| `route.item-type-ref-kind` | warning | A wikilink item type resolves to an entity that is not a flight-item-type. |
| `route.unresolved-at-stage-ref` | warning | A `[[link]]` in an `at-stages` entry does not resolve in the organization. |

<!-- end of generated part -->
