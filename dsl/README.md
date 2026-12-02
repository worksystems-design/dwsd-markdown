# The DWSD DSLs

Some knowledge is easier to write as a small structure than as frontmatter: a board's
columns, a flight route's path, a centered view of the organization. DWSD writes it as
**plain YAML in a fenced block** of a Markdown file (or in a file of its own). These pages
define the structure of each of these languages; they are part of the format and are
versioned with it ([conventions](../conventions.md) › Format versions).

| DSL | Fence tag | Own file | Page |
|---|---|---|---|
| Board | `dwsd.board` | `.dwsd-board` | [board.md](board.md) |
| Flight route | `dwsd.flightroute` | `.dwsd-flightroute` | [route.md](route.md) |
| Topology | `dwsd.topology` | `.dwsd-topology` | [topology.md](topology.md) |
| Org chart | `dwsd.orgchart` | `.dwsd-orgchart` | [orgchart.md](orgchart.md) |
| Units | `dwsd.units` | `.dwsd-units` | [units.md](units.md) |
| Change trail | `dwsd.change-trail` | `.dwsd-change-trail` | [change-trail.md](change-trail.md) |

What each view means is described in [conventions](../conventions.md) › Embedded DSL fences
and on the type pages; these pages define the structure, and win where the two differ.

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
