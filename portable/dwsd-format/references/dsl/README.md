# The DWSD DSLs

Some knowledge is easier to write as a small structure than as frontmatter: a board's
columns, a flight route's path, a centered view of the organization. DWSD writes it as
**plain YAML in a fenced block** of a Markdown file (or in a file of its own). These pages
define the structure of each of these languages; they are part of the format and are
versioned with it ([conventions](../conventions.md) › Format versions).

| DSL | Fence tag | Own file | Page |
|---|---|---|---|
| Board | `dwsd.board` | `.dwsd-board` | [board.md](board.md) |
| Change trail | `dwsd.change-trail` | `.dwsd-change-trail` | [change-trail.md](change-trail.md) |

The flight route, topology, org chart and units DSLs follow; until then
[conventions](../conventions.md) › Embedded DSL fences and the type pages describe them.

For each DSL:

- **`<kind>.md`** — what it is for, the fence, and the structure (keys, forms, retired keys,
  diagnostic codes), the tables generated from the key list.
- **`<kind>/<kind>.keys.json`** — the key list as data.
- **`<kind>/<kind>.schema.json`** — a JSON Schema (2020-12) of a correct block, read as YAML
  (core schema).
- **`<kind>/conformance/`** — correct and incorrect examples with the codes a reader
  reports.
- **`<kind>/<kind>.parser-lags.json`** — where today's reference reader is more lenient than
  the schema without saying so; informative.

A reader is tolerant: it ignores what it does not know and never refuses a file. The schema
describes what a writer should produce.
