# Conventions

Rules that apply to **every** entity, regardless of type. Each type's spec page only
adds what is specific to it.

## One file, one entity

An organization is a folder of Markdown files. Each `.md` file is exactly one entity.
Files are grouped into per-type subfolders, but the folder is a convenience — the
**`type:` field decides the type**, not the folder.

Entities fall into four **categories** — but these are conceptual, **not folders**. Each
type keeps its own flat plural folder (`individuals/`, `roles/`, …, `signals/`, …); the
category is a way of thinking about an entity, not a directory.

- **Structure** — the organization's makeup (who, and how they're organized): individual,
  role, unit, work-system, ai-agent, automation.
- **Flow** — how work is coordinated and flows: interaction, meeting, agreement, mandate,
  flight-item-type, flight-route, visualization.
- **Change** — working *on* the system: signal, insight, driver, proposal,
  organizational-decision-record. These **look at** the organization and decide about it; they
  are not part of it. The category spans two phases of that work (see below).

### The Change category spans two phases

The five Change types divide by the phase of change work they belong to — two of the five
D-MADE phases (Define · Map · **Assess** · **Design** · Elevate):

| Phase | Types | What it does |
|---|---|---|
| **Assess** | `signal` · `insight` · `driver` | Reads the organization as it is — selected data, its interpretation, and the need that follows |
| **Design** | `proposal` · `organizational-decision-record` | Says what should be instead — a proposed response, and the decision once taken |

**Define** is the starting point: what you want to achieve or what is bothering you right now,
and who should have a say. It produces goals or a tension, and no Change type belongs to it.
**Map** is the topology itself (the as-is picture), and **Elevate** — actually moving from as-is
toward to-be — is deliberately **not** modeled here: it is facilitation work (experiments, guides,
katas), a practice artifact rather than a record, and it belongs elsewhere.

The phases are a way of *thinking* about these five types. They are **not** how a reader filters
them: what matters when working is whether something is still **in flux** (signal → proposal) or
**decided** (the ODR, and the agreements that follow). Those two cuts run across each other on
purpose — `proposal` is Design by phase but still in flux by status.

```yaml
---
type: individual
---
```

A file with **no frontmatter**, or with an **unknown/missing `type`**, is silently
skipped by the parser. It is not an entity.

**Types that are not entities.** Two `type` values name a note on purpose: `readme` (the
org's README) and `tour` (a guided reading tour through an org's files). They are not
entity types — no tool lists, counts or links them as entities — but they give the file
the non-empty `type` that OKF asks of every Markdown file (see `okf.md`). Their frontmatter
holds `type` and nothing else, except the README's `dwsd-format`; tools that stamp
entities on save (`updated_at` and the like) leave these files alone.

**The org's README.** A `README.md` at the org root is such a file, with `type: readme`. For lack of anything
better, its first `#` heading serves as the organization's name and its first paragraph
as its description — a tool that shows the org reads them from there, as written. There
is no extra key for name or description, and nothing else in the README is read, except
the format id below.

**The format id.** The README's frontmatter holds **exactly two keys**, `type: readme`
and `dwsd-format`: the **format version** the folder is written to, quoted
(`dwsd-format: "1.0.0"`). The README stays a note. What the version means, how readers
treat it and when writers move it: [Format versions](#format-versions).
A `README.md` that carries `dwsd-format` marks the **organization's root**: a tool that
looks for the organization a file belongs to walks up to it, and wikilinks resolve within
that folder. The organization as an entity is its root unit (`unit-type: company` or
similar), not the README.

```markdown
---
type: readme
dwsd-format: "1.0.0"
---

# Goldcrust Bakery

A small, fictional bakery described in DWSD: …
```

**Notes.** Such files — a README (`type: readme`), a tour (`type: tour`), any page without
a `type:` — are **notes**. A
wikilink may point at a note and then resolves (it is not broken), but a note is not a node
in the organization's graph, and the wikilinks inside it are not relationships.

**Host files.** A host may keep files of its own in an org folder — guides, drafts,
anything the org model does not describe — in folders of its own, with any `type` it
likes. The format does not list them. The **model folders** are the per-type folders the
contract names for each entity type (`folders`), directly under the org root: `units/`
and `work-systems/` for `unit`, `decision-records/` for the decision record, and so on.
Inside a model folder, a `type` the contract does not know is reported as a likely typo.
Anywhere else, such a file is a note: no warning, its links resolve, it is not in the graph.
The `type:` field still decides — a `type: role` file outside `roles/` is a role. Since
format 1.2.0; under 1.0 and 1.1 an unknown `type` is reported wherever it stands.

**Attachments.** Images and other files that are not Markdown — a photo of a flipchart, a
PDF — are not entities. Keep them in an `attachments/` subfolder next to the pages that use
them (`sessions/attachments/`, `interactions/attachments/`), and give each a name unique
in the organization (the page's name plus a suffix), so tools that find files by name
still find the right one. Embed them as a plain Markdown image or link with a relative
path: `![14:32](attachments/2026-12-16-module-3-14-32.jpg)`. An `attachments/` folder is
allowed inside a model folder, and nothing in it is read as an entity.

## Format versions

The format is a contract between an org folder and every tool that reads or writes it. It
has a version of its own, `MAJOR.MINOR.PATCH`, independent of any tool, package or plugin
version. An org names it in its README (`dwsd-format: "1.0.0"`, above); `CHANGELOG.md`
names it on each entry that changes it, on a line `Format: x.y.z`.

**What it covers.** Everything a file in an org folder may contain, and what it means: the
types, their frontmatter keys and values, the discriminators, the relationship and wikilink
rules, the folder layout, the body sections a tool reads, and the grammar of the embedded
fences (their keys and syntax). Not covered: how a renderer draws a picture, the wording of
the spec, the plugin skills, and the versions of tools.

**Which step.** Ask of each change: is every file that was correct before still correct,
and does it still mean the same?

| Step | When | Examples |
|---|---|---|
| **Major** (`2.0.0`) | No — an existing file becomes incorrect, or reads differently. Always comes with a migration. | a key renamed without an alias; a new required field; a type or value removed; a value changes its meaning; an allowed set shrinks |
| **Minor** (`1.1.0`) | Yes, and new files may use something new. It only adds. | a new type (`mandate`); a new optional key; a new value in an allowed set; a new fence key; an old spelling accepted as an alias; the contract describes something it did not before (field kinds, 1.4.0) |
| **Patch** (`1.0.1`) | Yes, and nothing new is allowed. A rule is worded more precisely. | a sentence that two readers took two ways now says one thing — the one tools already follow |

- **When in doubt, take the higher step.** A clarification that turns out to change what is
  correct is a minor or a major, not a patch.
- **Typos, examples, type-page prose and skills** need no version; their entries carry no
  `Format:` line.
- **An old spelling retires in two steps.** A minor makes the new spelling current and keeps
  reading the old one as an alias, with an info; only a later major drops the alias.
- **The fence grammar counts.** A change to it reaches orgs only through an entry here: the
  DSL marks such changes `fence grammar` in its changelog, and this spec decides the step.
- **Every major entry describes its migration in words**, for people and agents without the
  tool; the migration itself is a script that ships with the DSL library.

**Reading.** A reader never refuses a folder.

- It reads every form of a major version it supports, and the aliases that version keeps.
- A newer minor of a major it knows: it checks against the newest minor it knows, and warns.
  That is safe, because a minor only adds.
- An unknown major: it warns and skips the format checks.
- No id, or one it cannot parse: it warns and reads on as best it can.
- A tool declares the range it supports (for example `>=1.0 <2`); its own version stays free.

**Writing.** A writer that changes a file anyway brings it to the current form of its major
version in the same commit (`focus:` → `around:`). When what it writes needs a newer minor —
a mandate file in a 1.0 org — it raises the README's id to that minor in the same commit.
Three limits: **one commit** (never a 1.1 file in an org that still says 1.0); **upward
only**, and only to a version the writer itself knows; **only the version line** of the
README changes, the rest stays byte for byte. Anyone who may write may do this.

**Major jumps.** A writer never crosses a major on its own. A migration to a new major is
offered as a proposal: the owner sees the diff and accepts or declines, as with a dependency
update. Until then, tolerant reading carries the folder. Each migration step is a commit of
its own, carries the new id, and can be reverted.

**The checkable part.** What a tool can check in one file without the rest of the org — the
types, which of them are entities, their required keys, their model folders, conditional
requirements — is in `contracts/<major>.<minor>.json`, one complete file per minor (a
patch changes nothing that can be checked). Tools read it as data instead of copying this spec.

Since 1.4.0 the contract also names each type's **frontmatter fields** (`fields`, plus
`shared-fields` for the keys every type may carry): their `kind` (`string`, `date`,
`datetime`, `enum`, `token-or-list`, `wikilink`, `locator`, `object`, and since 1.6.0
`text-or-wikilink`: free text, or a link that must hit its `targets`), their `aliases`, the
`values` of an enum or a discriminator (`open: true` when the vocabulary is open), and the
`targets` a link may point at. A target is a type name, `work-system` (a unit whose
`unit-type` includes `work-system`), or `any`; without `targets` a link may point at any
entity. A `wikilink` or `locator` field may always hold a list (see the relationship rules);
a `locator` may also be a bare `[[entity]]`, and its `targets` apply to that bare form only
(a positioned locator points into a board or route file). The fields are the **known keys**, not a
closed list: a key of the author's own stays allowed. The type pages and the contract say the
same thing; `python contracts/check-fields.py` reports any key that is on one but not the
other.

Since 1.11.0 the contract also lists, under `managed`, the **places in a file that tools
read by their form** — fences, container tables, headings, mandate sections, Live Links,
Mermaid click targets — each with where it stands, its form and what you get for keeping to
it. Everything else in a body is free text.

**Findings about the id.** Every tool reports them with the same codes, which this spec
owns. None is an error, so they never change a check's exit code.

| Code | Severity | When |
|---|---|---|
| `format.missing` | warning | no README with `type: readme` above the file, or no `dwsd-format` in it; the format checks are skipped |
| `format.unparseable` | warning | neither three numbers (`"1.0"` and `"v1.0.0"` are not) nor a known alias |
| `format.unquoted` | warning | the id is written without quotes |
| `format.alias` | info | a date alias; the report carries the version it stands for |
| `format.newer-minor` | warning | a minor newer than the tool knows; checked against the newest it knows |
| `format.unknown-major` | warning | a major the tool does not know; the format checks are skipped |
| `format.raise-missing` | warning | (org check only) a file uses something a newer minor added than the README names |

**Before versions.** Until `1.0.0` the id was the date of a `CHANGELOG.md` entry.
`"2026-10-24"` and `"2026-10-25"` are aliases of `1.0.0`: a reader treats them as 1.0.0, and
a writer may replace them with `"1.0.0"` under the rules above.

**Quote it.** Unquoted, YAML reads `1.0` as a number. The id is three numbers and nothing
else: no `v`, no pre-release tag.

## Filename = label = slug

The filename without extension is both the **display label** and the source of the
**slug** (the stable id used in wikilinks and internally).

- `individuals/Aaron Turner.md` → label `Aaron Turner`, slug `aaron-turner`
- Spaces and non-ASCII are allowed in filenames; the slug is normalized.

**A wikilink finds its target by label, never by slug.** Cut the target at `|`, trim the
surrounding whitespace, and compare **keys**: `key = NFC(lowercase(NFC(label)))`, with
plain Unicode lowercasing (no locale rules, no full case folding), and no character
dropped or transliterated. The same rule holds for every wikilink — frontmatter and body.

| Target | File | Match? |
|---|---|---|
| `[[café]]` | `Café.md` | yes — case |
| `[[Café]]` (`e` + combining accent) | `Café.md` (`é`) | yes — NFC |
| `[[STRAẞE]]` | `Straße.md` | yes — `ẞ` lowercases to `ß` |
| `[[STRASSE]]` | `Straße.md` | **no** — `ß` is not folded to `ss` |
| `[[Mueller]]` | `Müller.md` | **no** — no transliteration |
| `[[Bakery  Ops]]` (two spaces) | `Bakery Ops.md` | **no** |

Two files with the same key in one organization are an error — labels are unique. The slug
(`aaron-turner`, umlauts spelled out) serves URLs and internal ids only; it is lossy, so it
is never used to match a link.

### Rename, remove, change type

Because the filename is the identity, **renaming a file renames the entity** — update
the wikilinks that point at it.

- **Rename** — allowed. Update every link to the old name **in the same commit**:
  frontmatter, body, and the file part of locators. `same-as:` entries travel with the
  file; the id over there stays the anchor.
- **Remove** — whoever removes a file resolves the links to it, as when renaming. A
  frontmatter link to it is taken out. A body link either points to the successor or
  becomes plain text (the name without brackets). Git keeps the removed file; nothing else
  needs to.
- **Change type** — allowed. Afterwards the file must be correct for its new type: its
  required fields, the targets its relationship keys allow, keys the new type does not
  define, and `flightlevel` when it becomes (or stops being) a work system.

A decision and its implementation are two moments: while an
`organizational-decision-record` is accepted, the files it retires still exist and its
links still resolve. Links into the void appear only when the files go — that is the
commit that resolves them.

## Relationships are wikilinks

Connections between entities are expressed in the frontmatter as Obsidian-style
wikilinks pointing at the **label** of the target:

```yaml
member-of: "[[Sales Team]]"          # single
role-keeper:                          # or a list
  - "[[Head of 3P]]"
  - "[[Head of 4P]]"
```

- `[[Target]]` and `[[Target|Alias]]` both resolve to `Target`.
- A field can hold a single wikilink or a list of them.
- The target is a label, matched as above. An unresolved target is kept as a dangling
  reference.
- **Every wikilink in the frontmatter is a relationship** — under any key, single or in a
  list. The keys in the table below carry a defined meaning (structure or flow, up or into
  the detail, a locator). Any other key — `derived-from`, `delegator`, `decision-makers`,
  or a key of the author's own like `mentor:` — is a plain **link** named by its key: it
  connects the two entities, but no view draws a marker from it. Wikilinks in the body
  are references, not relationships; so are [Live Links](#live-links-an-object-in-another-system-named-in-the-text)
  to objects in other systems.

**Links from a Mermaid node.** A ```` ```mermaid ```` fence in the body may link a node to
a file of the org with a `click` line. The target is a body reference like a wikilink: it
is read, a tool that renames the file updates it, and it is not a relationship.

```mermaid
flowchart LR
  A[Baking Agreement] --> B[Morning Bake]
  click A "[[Baking Agreement]]"
  click B "../interactions/Morning%20Bake.md"
```

- **`"[[Label]]"`** is the recommended form, resolved like a wikilink: it survives a moved
  file and a type change. It may carry what a locator names after the file
  (`"[[Morning Bake]]/col:Doing::in"`): the reference is still to the file, the suffix says
  where in it a host may go; it adds no relationship, and a rename rewrites only the name.
- **A relative path** to a `.md` file of the org, with spaces as `%20`, is read as well
  and resolved as that file; a `#fragment` names a heading in it.
- Both `click A "<target>"` and `click A href "<target>"` (with an optional tooltip and
  `_blank`) count; a callback form is not a link. Mermaid's grammar decides what a click
  line is: only in the diagram types that know `click` (flowchart / graph, classDiagram,
  gantt), one statement per `;`, and `click A,B "…"` names each node. Other keywords that
  link (classDiagram's `link`) are not read.
- An `http(s)` URL, another scheme, an absolute path (`/x.md` — its root is not defined
  here), a bare anchor or a file that is not `.md` is an ordinary link, not a reference.
  A target that resolves to no file is a dangling reference, as elsewhere in the body.
- Mermaid keeps one link per node: the last `click` statement **with a target** for a node
  wins, whatever form the target has; there is no fallback from one form to the other. A
  later callback or a malformed statement does not retire an earlier link. A fence without
  a diagram keyword Mermaid knows has no clicks. Many Markdown viewers render Mermaid with clicks
  disabled, so a click works where a host resolves it.

### Relationship fields

Both hyphen and underscore spellings are accepted (`reports-to` = `reports_to`).

| Field (variants) | Meaning |
|---|---|
| `reports-to` / `reports_to` | Reporting line — **individuals only** (individual → individual) |
| `member-of` | Membership in a unit / work system in the formal structure (*Aufbauorganisation*) — an **individual** or a **unit** can be a member |
| `contributes-to` | A work system contributes to a higher-level work system |
| `role-keeper` / `role_keeper` | Who holds this role |
| `for-domain` / `for_domain` | The **domain** — a work system, a role or a unit — that a role, agreement, mandate, interaction (or meeting), AI agent, ODR, driver or proposal is scoped to, and that a flight route (in its `dwsd.flightroute` block) names as the domain **responsible** for the route — points *up*. Naming a role lands the entity on every keeper of that role |
| `interaction-of` | The **board (position)** an interaction is of — points *into the detail*: a board **locator** `[[Board]]/col:Column::in` (or `[[Board]]#dwsd.board::in` for the whole board; `#dwsd.board:<id>` when the file holds several boards), or a bare `[[entity]]` — a work system, a unit or a person |
| `agreement-of` | The **board (position)** an agreement is of — the same board **locator** as `interaction-of` (or a bare `[[entity]]`); coexists with `for-domain` |
| `mandate-of` | Where a **mandate** hangs — the same **locator** as `interaction-of` (or a bare `[[entity]]`); coexists with `for-domain` |
| `bound-to` | Where an **AI agent**'s surface appears — the same **locator** as `interaction-of` / `agreement-of` (or a bare `[[entity]]` — a work system, a unit or a person) |
| `observes` | What a **signal** or **insight** observes — what was seen / interpreted — a work system, a unit, a person, or another entity; or, since format 1.3.0, a place in the detail: the same **locator** as `interaction-of` (a board position or a route stage) |
| `derived-from` / `derived_from` | What this entity **emerged from** — the shared lineage key, see below |
| `uses-route` | The flight route an entity uses |
| `defined-for` | The entity something is defined for |
| `visualization-of` / `visualization_of` | The work system a visualization renders |

> **Up vs. into the detail.** `for-domain` names the **domain** (points *up*);
> `interaction-of` / `agreement-of` name a **board position** (a locator — points
> *into the detail*). A domain is a work system, a role or a unit — any named grouping that
> decides something for itself: a department, a site, a circle that governs without running a
> flow. `for-domain` never names a person — a decision about a person is anchored through the
> role the person keeps, and it then shows on the box of every keeper of that role (one hop:
> the role's own `for-domain` is not followed further). A board is **not** a work system, so
> the two coexist and neither field
> is overloaded to mean both. A board renders exactly one work system (`visualization-of`), so
> the work system is **inferable** from the board — `for-domain` is therefore optional, and
> stating it is just clearer. If both are present and the board's work system differs from
> `for-domain`, that mismatch is something a validator can flag. On a flight route,
> `for-domain` says who takes care when the route changes; the work systems the route flows
> through are derived (`bound-to` → board → `visualization-of`), never authored there.
>
> **The locator** (`interaction-of` / `agreement-of` / `mandate-of` / `bound-to`) is **value-polymorphic**: a
> bare `[[…]]` wikilink anchors to the **entity** it names — a work system, a unit, or a person
> (a 1:1, a personal working agreement) — wherever that entity is drawn (the topology, the org
> chart, the units view); a unit that is also a work system shows the same anchors in both
> pictures. A person and a unit never share a name — labels are unique in an organization
> (see above); a path form such as `[[units/Name]]`, still found in older files, resolves
> by its last segment. A value carrying a fence segment and/or a `/kind:Name` path is a
> **board-position** locator. The path drills in with
> `/`-chained `col:` · `lane:` · `group:` · `split:` · `stage:` segments and an optional
> trailing `::before` · `::in` · `::after` (bare = `::in`), e.g.
> `[[Sprint Board]]/col:Build/split:QA::before`. This is the **outside-in**
> direction; the board may also declare relationships **inside-out** with inline `agreements:` /
> `interactions:` keys on a column/lane/group (see [Embedded DSL fences](#embedded-dsl-fences)).
>
> **`stage:` anchors into a route, not a board.** The same locator can point at a **route
> stage**: `[[Route]]/stage:<itemType> @ <Band>::before|in|after`, where the name after
> `stage:` is the full `itemType @ Band` pair (single space each side of `@`), e.g.
> `[[Daily Replenishment Flow]]/stage:order @ Shops::before`. A stage whose item type is a
> wikilink is named by its link target, without brackets: `[[Feature Route]]/stage:Feature @ Train::in`
> for the stage `[[Feature]] @ Train`.
>
> **Which fence, which heading (format 1.10.0).** After the file, a `#` names a place in it:
>
> - **A fence** is named by its tag as the kind, a colon, and the fence's `id` (or, without
>   an id, its `title:`): `[[Ops Notes]]#dwsd.board:intake/lane:Expedite`,
>   `#dwsd.flightroute:standard/stage:order @ Shops`. **Short form:** when the file holds
>   exactly one fence of that kind, the fence segment may be left out —
>   `[[Bakehouse Production Board]]/lane:Expedite` — or written without a value,
>   `#dwsd.board/lane:Expedite`. The `id` wins over a title; a title that equals another
>   fence's id is ambiguous and reported, never resolved silently. Split at the first
>   colon only, so a title may contain one (`#dwsd.board:Ops: East`); `/`, `#` and `::`
>   stay out of identifiers. No number forms. In a file with several fences of that
>   kind a short form lands on every fence that has that path, as it always did; that is
>   rarely meant, so a validator warns, and a tool that adds a second fence of a kind
>   should rewrite the short forms into that file to the long form (tools give every new
>   fence an `id`, so the long form is always available).
> - **A heading** is named by its anchor as on GitHub: the heading text lowercased,
>   spaces to `-`, punctuation dropped, at any level (`#`, `##`, `###`): `## Service levels`
>   → `#service-levels`. A repeated heading gets `-1`, `-2` in order of appearance. Readers
>   also accept the raw heading text (`#Service levels`, as Obsidian writes it) and compare
>   it as an anchor. Only headings are addressable, not paragraphs or list items. A heading
>   anchor never contains a dot or a colon, so it cannot be mistaken for a fence segment.
>
> **Into a host fence (format 1.16.0).** A fence whose tag is a `<prefix>.<name>` outside
> `dwsd.*` ([Host fences](#host-fences)) is named the same way: `[[File]]#<tag>:<id-or-title>`,
> short form included. What follows it — its path kinds — is defined by the host that owns
> the tag; the trailing `::before` · `::in` · `::after` stays as everywhere. The format
> checks only the file and the fence: a reader links to the file and to the fence it finds
> by tag and id or title. When the file holds no fence of that tag with that id or title,
> it reports the info `locator.host-fence-not-found` (likely a typo). The path after the
> fence is not checked.
>
> **Earlier form.** Up to 1.9 a fence was named by its title alone, `#BoardName` (and
> `#Route Name` for routes). It is still read: a `#Name` that is no heading anchor and
> matches the title of a fence in the file names that fence. New files write the short
> form or the fence segment; the earlier form is dropped only in a later major.

### `derived-from` — the shared emergence key

`derived-from` says **what an entity emerged from**. It is a **shared key, not a per-type
field**: any entity may carry it, and it is documented here once rather than repeated on each
type page.

It traces the design conversation and what follows from it:

```
signal → insight → driver → proposal → organizational-decision-record → agreement(s)
```

Each step may name its origin — an insight the signal(s) it interprets, a driver the insight(s)
it answers to, a proposal the driver, an ODR the proposal, and an **agreement the ODR it
operationalizes**. That last link is what makes an ODR's *bundle* expressible: the agreements
belonging to a decision are exactly those whose `derived-from` names it. No separate bundle
field is needed — the bundle is the reverse reading of this key.

- **Optional everywhere.** An entity without `derived-from` is complete; the key adds lineage,
  it does not gate validity.
- **Single or list.** `derived-from: "[[X]]"` or a list, like every other relationship field.
- **Metadata only.** There is no `derived-from` relationship *type* — it is preserved and
  readable, but it resolves to no marker and creates no typed edge. Read backwards ("what did
  this come from?") it sits in the document; read forwards ("what came of this?") it needs a
  reverse index over the key.

> **Why a shared key and not a per-type field.** It used to be documented on each type that
> happened to use it, and the type that most needed it — `agreement`, the one that answers
> "why does this rule apply?" — never got it, because a per-type field has to be remembered at
> every new type and eventually is not. Documented once, that whole class of omission goes away.

### Shared optional fields

Like `derived-from`, these are documented once and may appear on any entity; no type page
repeats them.

| Field | Meaning |
|---|---|
| `tags` | Descriptive chips on **any** entity type — a list of short words, e.g. `tags: [core, pilot]`. The renderers read them from the entity's frontmatter wherever the entity is drawn (the topology, the org chart, the units view); the view documents (board, flight-route, topology, org chart, units) carry a document-level `tags:` as well. A tag is a label, not a relationship — it resolves to nothing |
| `same-as` | The same thing in another system — a list of counterparts, each `{system, id or url, instance?, label?, part?}`; see [`same-as`](#same-as-the-same-thing-in-another-system). Not a relationship |

## Structure vs. flow

Two orthogonal views of the organization, modeled with two different relationships. Keep
them apart — an entity can sit very differently in each.

- **`reports-to` → structure** (the formal reporting line — "who reports to whom").
  **Individuals only.**

- **`member-of` → structure** (the formal structure of the organization — the
  *Aufbauorganisation*: who or what belongs to which unit). `member-of` expresses
  *membership* in a unit or work system; an **individual or a unit** can be a member. It is
  not a flow edge. A unit's `member-of` is a strong hint at a relation in the line
  organization: governance, reporting, budget.

- **`contributes-to` → flow** (the *Ablauforganisation*: how work flows). A unit — a work
  system, or a team that runs none of its own — contributes to a work system: its work
  feeds it, and it sends delegates into that work system's meetings, in front of its
  board.

A **`unit`** is the structural grouping: a named grouping that one or more people, teams, or
other units belong to. It need not be a team — it can be an R&D department, a SAFe ART, or
any other named unit, and units can nest. A unit that runs its own work system is one (its
`unit-type` includes `work-system`, and it carries a `flightlevel`); a unit that only
contributes to another's work system is not. See
[`types/unit.md`](types/unit.md) and [`types/work-system.md`](types/work-system.md).

The unit tree **need not mirror the topology.** `contributes-to` already says how work
systems feed each other; `member-of` between work systems that only repeats it adds a
second copy of the same picture. Cut the units by whatever dimension the organization
actually groups by — departments, disciplines, sites — and let a unit carry `member-of`
only where it really sits inside such a unit. Where a work system is at the same time a
department — process and line organization in one — a team may carry both links to it:
`contributes-to` for the work it feeds, `member-of` for where it belongs in the line. A
person can be `member-of` a unit and a work system at once (a list).

### Agreements along `contributes-to`

A work system works by its own agreements **and by those of every work system it
contributes to**, up the `contributes-to` chain to the top (format 1.14.0). An agreement
that a higher work system made for itself — its `for-domain` names that work system, or its
`agreement-of` is that work system as a bare `[[entity]]` — also concerns everything that
feeds into it.

The same holds for a `team` that runs no work system of its own and `contributes-to` one
(format 1.15.0). Without a work system it has no governance of its own;
the agreements of the work system it helps with, and of everything above that, are the
ones it works by. Its own agreements, if it has any, come in addition.

- **Only along `contributes-to`.** `member-of` passes nothing on: belonging to a unit is
  structure, the agreements follow the flow.
- **Two parents, both chains.** A work system that contributes to two others works by the
  agreements of both; each agreement counts once. A cycle ends the walk.
- **A position stays a position.** An agreement anchored to a board position or a route
  stage up the chain binds the work done there, not every contributor.
- **Always in addition.** Nothing lower down cancels or replaces an agreement from above; a
  work system may agree on something stricter for itself. When two contradict each other, a
  reader shows both, each with the work system it comes from, and does not decide between
  them: a contradiction is something for the people involved to talk about.
- **Agreements only.** Mandates stay with their holder; a work system's
  `## Key Responsibilities` are not passed down.

How a tool presents the agreements from above (in full, as links, marked with their origin)
is its own business.

## Work systems are marked on `unit-type`

`unit` is the base structural type. **A unit is a work system when its `unit-type`
includes `work-system`** — it then carries the full domain description (Purpose …
Evaluation Schedule; see [`types/work-system.md`](types/work-system.md)) and a
`flightlevel` recording its flight level. A unit *without* `work-system` in its
`unit-type` is purely structural — e.g. a plain `unit-type: team`.

The marker is **explicit on `unit-type`**, not inferred from the presence of a
`flightlevel`. `flightlevel` is an attribute a work system carries — required on every
work system — but it is not what *makes* a unit one. This lets a single unit declare both
of its hats at once: a team that is also a work system is `unit-type: [team, work-system]`.

This is a deliberate simplification: a unit and "its" work system are modeled as **one
entity** wearing two hats — now stated literally by the multi-valued `unit-type` — not as
two linked entities. The cleaner two-entity model — where a work system can span several
teams, or a team can have none — was considered and dropped for simplicity.

> **`flightlevel`** is written as one word — no underscore, no hyphen.

### Reserved and descriptive `unit-type` values

`unit-type` holds two kinds of value, and they behave differently:

- **Reserved** — today **`work-system`** and **`team`**. A reserved value carries meaning
  in the model. It is part of the format, like a field name: it is always written in
  English, and tools match it without regard to case. A view may draw it as a mark of its
  own and may label it in the reader's language.
  - **`work-system`** makes the unit a work system, with everything that follows (flight
    level, topology, `contributes-to`, validation).
  - **`team`** marks a stable group of people who work together. Its **members** are the
    individuals whose `member-of` names it, and a view may show the team's size as their
    number — the members the org folder models, which can be fewer than the real
    headcount. Units that are `member-of` a team are not counted. A team is first a social
    group; whether it runs a work system of its own is a separate matter. If it does, it
    is `[team, work-system]`; if not, a plain `team`, which may still `contributes-to` the
    work system it sends delegates to; it then has no governance of its own (see
    [Agreements along `contributes-to`](#agreements-along-contributes-to)).
- **Descriptive** — every other value: `site`, `department`, `company`, `ART`, `Werk`, …
  An open vocabulary in the author's words and language. No tool derives anything from
  it. Views show it **exactly as written** — no capitalization, no label lookup — so an
  acronym is spelled the way the author spelled it (`ART`, not `art`).

A descriptive value becomes reserved only by a change to this spec, when the model gives
it a meaning (a mark in a view, a rule in validation). Until then it is description.

## Subtypes and kinds — the `<base>-type` key

Where a type has subtypes or kinds, the discriminator key is **named after the
base type** (`<base>-type`), not a generic `subtype`, so it reads unambiguously for both
humans and tools:

- `type: visualization` + **`visualization-type: board`**
- `type: unit` + **`unit-type: team`**

A `<base>-type` discriminator holds a **single token or a YAML list** — a list when the
entity is several kinds at once. This is what lets a unit wear two hats:

- `type: unit` + **`unit-type: [team, work-system]`** — a team that is also a work system.

Every `<base>-type` (`unit-type`, `visualization-type`, `agreement-type`,
`interaction-type`) accepts a list; in practice only `unit-type` uses it today.

**A meeting is an interaction** whose `interaction-type` holds the token `meeting` (alone
or in a list, matched without regard to case). There is no `type: meeting`; a reader may
accept it as an old spelling of the same thing, and a validator warns.

## Tracking fields

Optional provenance/timestamps. Hyphen and underscore spellings both accepted:

```yaml
created_at: "2026-03-15"
updated_at: "2026-03-20"
created_by: "thomas"
```

## `same-as` (the same thing in another system)

An entity that also exists in another system — a team that is also an Atlassian team, a
board that was built as Jira boards — names those counterparts in `same-as:`, a list.
Each entry says: *this entity (or this part of it) is the same thing as that object over
there.*

```yaml
same-as:
  - system: atlassian
    instance: "<org-id>"
    id: "<team-id>"
    url: "https://home.atlassian.com/o/<org-id>/people/team/<team-id>"
    label: "Bakehouse Crew"
  - system: okr-tool
    url: "https://okr.example.com/…"
```

| Key | Required | Meaning |
|---|---|---|
| `system` | yes | The system the object lives in: the thing an agent talks to, with its own interface and its own ids. A short lowercase word of the organization's choice; the format names none. One object, one word: name the same object with the same word throughout the org. The host of a URL does not say it (custom domains, several hosts per system). |
| `id` | one of `id` / `url` | The object's own identifier in that system — the stable one (for Atlassian the ARI where there is one; for a Jira issue the numeric id, not the key, which changes when the issue moves). It carries the identity. |
| `url` | one of `id` / `url` | The address a person opens in the browser, copied as it is; a permalink where the system offers one. Never an API endpoint. A tool may refresh it. |
| `instance` | no | The space in which `id` is unique — a site, an organization, a workspace, a tenant — as the system names it: its own stable identifier where it has one, else a host. Give it when neither `id` nor `url` tells which one is meant. |
| `label` | no | The object's name over there, a snapshot. Optional also because it carries a name from that system into the org. |
| `part` | no | Which part of this entity the object is the same as: what a locator names after the file (see [Relationship fields](#relationship-fields) › Which fence, which heading), without the `::before` / `::in` / `::after` slot — `"/lane:Expedite"` (in the file's one board), `"#dwsd.board:intake/lane:Expedite"` (one of several boards), `"#dwsd.board:intake"` (a whole board), `"/stage:order @ Shops"` (a route stage), `"#service-levels"` (a section of the body, by its heading anchor). Without `part` the whole entity is meant. |

- **Several entries are normal**, also several on the same system: a team can be an
  Atlassian team, a directory group and an OKR-tool group at once; a board with three lanes
  can be three boards over there plus one page that shows them together (three entries with
  `part`, one without); a long agreement written over there as three pages is one agreement
  here, with one entry per page and `part: "#<heading-anchor>"` on the section each page holds. The same object may also be named from two files (a lane and a
  route stage that are the same work); that is not an error.
- **An entry with only a `url` is complete.** Taking an address apart into `id` and
  `instance` needs knowledge of that system, and every system builds its addresses
  differently; a tool that knows the system may add them later.
- **Not in the entry:** the kind of object (a tool that knows the system reads it from the
  `id` or the `url`), anything about the tool or connection that reads it, versions of the
  other system or its API, and the state of any synchronization. They belong to the tools.
- **No direction.** `same-as` does not say which side leads or which way a synchronization
  runs; that is the tools' business too.
- **Not a relationship.** Relationships are wikilinks to files of the org; `same-as` points
  out of it. Renderers do not draw it as an edge, and a validator cannot check that the
  object over there exists. Renaming the file keeps the entries; the `id` over there stays
  the anchor.
- **Publishing.** A tool that publishes a snapshot of the org publishes `same-as` with it,
  so an internal URL or label is public there unless the publisher drops it.

**Earlier forms.** Before 1.10.0 the counterparts were a `sources:` map, one key per
system, and some files carried flat `atlassian_id` / `atlassian_url` fields. Both are still
read: each `sources:` key is one entry with that key as `system` (its `id` and `url`
carried over), and the flat pair is one entry with `system: atlassian`. A file that has
`same-as:` and an earlier form is read as the union. Write `same-as:` in new files; the
earlier forms are dropped only in a later major.

## Live Links (an object in another system, named in the text)

Body text often names an object that lives in another system: an objective in an OKR tool,
an epic in an issue tracker, a wiki page. A **Live Link** is a plain Markdown link that
says which system and which object it means, in the link's title:

```markdown
The bakery works toward [a quick yes for wholesale customers](https://okr.example.com/goals/12 "okr-tool:GC-12").
```

- **The form.** An inline Markdown link `[text](url "system:ref")`. A title that matches
  `^[a-z][a-z0-9-]{0,31}:\S+$` makes the link a Live Link: `system` is the part before the
  first colon, `ref` everything after it, as written (a ref may hold colons).
  Any other title is an ordinary tooltip, and the link an ordinary link. The title may be delimited by `"…"`, `'…'` or `(…)`, as CommonMark allows; a backslash
  before ASCII punctuation is resolved (`\"` → `"`), nothing else is decoded (no HTML
  entities). An image (`![…](… "okr-tool:x")`) is never a Live Link.
- **`system`** uses the vocabulary of [`same-as`](#same-as-the-same-thing-in-another-system)
  — one object, one word.
- **`ref`** is the key or id **as that system shows it to people** (`GC-12`, `PROJ-481`).
  Whether it is a key or a stable id is the reading tool's knowledge of that system, not
  the format's.
- **The `url` carries the identity.** It is the address a person opens, copied as it is,
  never an API endpoint; when the url and the ref disagree, the url wins. The title's ref
  and the link text are reading aids for people and tools. The link stays clickable in any
  Markdown viewer, with or without a tool that knows the system.
- **Where it is read.** In the body only, on prose lines: not in the frontmatter (there an
  object over there is a `same-as` entry), not inside fences or inline code, not in images.
  Only inline links on one line count: a reference-style link (`[text][1]`), an autolink
  (`<https://…>`) or a link broken across a line is not a Live Link.
- **Not a wikilink, not a relationship.** A Live Link is never matched against file labels
  and is never a broken link, whatever its target. Like a wikilink in the body it is a
  reference: it connects nothing in the org's graph. A tool may list where a given object
  is referenced (file, nearest heading).
- **Case counts.** `okr-tool:GC-12` and `okr-tool:gc-12` are two refs as written; a tool that
  knows the system may treat them as one.

**For hosts and tools (guidance, not part of the format).** A host that knows the system
may resolve a Live Link live and show the object's current title or state next to the
link; without a connection it shows the link text and the link still works. A tool may
refresh a stale ref or link text, but never rewrites a file silently: the change is a
diff someone sees. A validator reports a ref that no longer resolves; it is a finding,
not an error in the file. Resolved data (state, progress, owner) never goes into the
file.

## Modeling notes in the body

Body text tells the organization's story. Where a file explains how it is **modeled** — why
it is anchored here, why a field is set or left out, which locator it uses — put that in
**one callout at the end of the file** (after any `## In context` view), as a GitHub alert:

```markdown
> [!NOTE]
> **Modeling note.** Anchored on the [[Daily Replenishment Flow]] where the dispatch
> stands on the shelf (`dispatch @ Shops::in`).
```

Readers can skip it; tools can tell it apart from content. Place it next to a passage only
when it explains that one passage and would lose its meaning at the end. Wikilinks inside the callout
are ordinary wikilinks. A file with nothing to explain about its modeling has no callout.

## Mandates — what a holder must or may do

A **mandate** is something a holder must or may do: open the building, count the stock,
spend up to a limit, decide who gets a key. The **holder** is the file the mandate is
written in — an `individual`, a `role`, a `unit` (work systems included) and, preliminary
like the type itself, an `ai-agent`. Nothing requires mandates; an org without a single
one is complete.

**Mandate or agreement?** In an organization nearly everything is agreed in the end. The
difference is who can change it: an **agreement** is changed by its parties together; a
**mandate** is handed to its holder by someone with the power to do so — a domain or a
person, the **delegator** — who can widen, narrow or withdraw it alone. That is a way of
reading, not a field.

Mandates sit under any of these body headings, each optional:

| Heading | Holds |
|---|---|
| `## Accountabilities` | what the holder **must** do |
| `## Decision Rights` | what the holder **may** decide or do |
| `## Key Responsibilities` | on a work system: what it **must** deliver (its accountabilities) |
| `## Mandates` | either, for whoever prefers the general form |

Each takes a list, prose, or a two-column table. A row whose `Mandate of` holds a
locator **shows as a mandate chip** where the locator points — on a board position, a
route stage, a meeting, a work system — as an interaction row with `Interaction of` does
in a meeting's table. A list item, a sentence or a row without a locator is read, not
drawn.

```markdown
## Decision Rights

| Name                                               | Mandate of                              |
|----------------------------------------------------|-----------------------------------------|
| Decide who else holds a key                        |                                         |
| Set the back-door delivery slot with [[Deliveries]] |                                        |
| Pull the next batch when the shelf runs low        | [[Shop Board]]/col:Reorder::before |
| [[Market Street Opening Hours]]                    |                                         |
```

- **Name** — the mandate in a short sentence, **including how free the holder is** and
  with whom: "with [[Deliveries]]", "up to $200 alone", "within the band [[…]] sets". Or a
  `[[…]]` link to a mandate file (below).
- **Mandate of** — optional: where the mandate hangs, as a locator — the same form as
  `interaction-of` and `agreement-of`; a relative locator inherits nothing, since a
  mandate's holder is not a board.

There is no fixed scale for how free a holder is. An organization that wants a shared one
may agree on it and use its words in the names; John Cutler's
[Mandate Levels](https://cutlefish.substack.com/p/tbm-2752-mandate-levels), from a very
specific mandate to a very general one, are an inspiration for that — not a grade, and
not part of the spec.

**How the holder decides is its own business.** A person decides alone; a role through its
keeper. A unit settles internally how it uses a mandate — who may act alone, up to what,
when two decide together — and may record that in one of its agreements (`for-domain` or
`agreement-of` naming the unit). When it records nothing, the org does not say; readers
say so rather than assume.

**A row has no identity of its own** — the same rule as a meeting's `## Interactions`
table ([below](#how-do-i-refer-to-an-interaction-from-a-meeting-table)). When a mandate
gains weight — a band it must stay in, a delegator worth naming, a history, something that
wants to link to it — **pull it out into a [`mandate`](types/mandate.md) file** and name
that file in the `Name` column. The file is the source: `Mandate of` stays empty, the file
says where it hangs in `mandate-of`. Many such files mean many names; collisions are
handled by the label rules above, like any other file.

Mandates can be written as prose first and turned into rows later — the `extract-mandates`
skill proposes the rows from the text.

## Reading guide

How the model is meant to be used and read — by people and by agents. Nothing here adds a
field; it settles how existing structure is interpreted.

### How do I refer to an interaction from a meeting table?

A meeting's `## Interactions` table names small interactions inline, one per row. When one
of them gains weight — it needs its own description, someone wants to anchor something to
it or link to it — **pull it out into its own interaction file** and name that file in the
row's `Name` column:

```markdown
| Name                       | Outcome | Interaction of |
|----------------------------|---------|----------------|
| [[Where is each feature]]  |         |                |
```

- **There is no locator for a table row.** Locators say *where something hangs* (a board
  position, a route stage, an entity); they never point at a line in a document. To make
  a row addressable, give it its own file.
- **The file is the source.** For a `[[…]]` row, `Outcome` and `Interaction of` stay empty;
  the outcome is in the file's body, the anchor in its `interaction-of`. If a cell is
  filled anyway, it is a copy: the file wins, and a validator reports any difference.
  Values from row and file are never merged and never silently dropped.
- **The way back needs no field.** The table links the file, so its backlinks name the
  meeting that embeds it.
- **Readers read the table in reverse:** meeting → row → anchor. For a `[[…]]` row they
  take outcome and anchor from the file.
- The same holds for an agreement container: `## Agreements` with its `Agreement of`
  column.

## Anchors and around

Two ideas carry every picture of the organization, and they point in opposite directions.

- **An anchor says where an entity sits.** It is written in the entity's own file:
  `for-domain` anchors it up, to the domain that decides about it; a locator
  (`interaction-of`, `agreement-of`, `mandate-of`, `bound-to`) anchors it into the detail — an entity, a
  board position or a route stage; `observes` anchors a signal or an insight to what was
  seen — an entity, or, with a locator, a board position or a route stage. Every view finds an entity through its anchors and shows it on the box, column or
  stage it is anchored to.
- **`around:` says from where the organization is looked at.** Each inferred view —
  topology, org chart, units, change trail — takes `around:`, a wikilink or `self` (the
  entity whose file hosts the fence), and draws the organization from that entity outward,
  as far as `radius:` reaches. `around:` belongs to the view, not to the model: changing it
  changes what is shown, never what is true.

Anchors are written once, from each entity outward; `around:` reads them back from any
point. An org chart with `around: self` in a person's file shows that person's line; the
change trail with `around: self` in a decision record shows where the decision came from
and where its agreements landed. Same files, read from a different place.

**Radius** is how far a view reaches around its center, counted in that view's steps:
`0` is only the center, `inf` everything. Each view names its step — the org chart a
reporting line, the topology a relationship hop between work systems, the units view a
`member-of` step, the change trail a link of the ladder — and may count directions separately (`up`, `down`,
`lateral`). A tool that shows the organization from a center uses the word the same way
and says what its step is.

## Embedded DSL fences

The **structure** of each fence — keys, forms, retired keys, diagnostic codes — is defined in
[`dsl/`](dsl/README.md), one page per DSL with a JSON Schema and conformance examples (since
1.13.0). This section says what each view shows; where the two differ, `dsl/` wins.

### Host fences

The tags that start with `dwsd.` belong to the format; no host defines a `dwsd.` tag of its
own. Any other tag of the form `<prefix>.<name>` is a **host fence** (format 1.16.0): a
tool may define one for its own purposes, under a prefix of its own, and describe its keys
and its locator path kinds itself. Tags without a dot (`mermaid`, `python`, …) are ordinary
code blocks, as before. A host fence is plain YAML like the others. A reader that
does not know the tag leaves the fence as it is: no finding, no rendering beyond a code
block, and locators into it resolve as far as the file and the fence
([Which fence, which heading](#relationship-fields)). The format makes no promise about a
host fence beyond that.

A tag is the fence's name and does not change when the tool or its terms change. If a host
fence becomes part of the format, its old tag stays readable as an alias **for good**: it
never retires, so no locator into it ever has to move.

Six fence tags are parsed and rendered by the app. All six DSLs are **plain YAML**,
and all fence tags use the dot form. The first two are tied to a type and are **authored**;
the other four are **inferred views** that may appear in any entity body — the topology,
org chart and units view may also stand alone as a file (see below):

- `visualization` (boards) → ```` ```dwsd.board ```` — columns, lanes, groups, and inline
  inside-out `agreements:` / `interactions:`; no inline sugar; the board name is the
  shared `title:` header key. See [`types/visualization.md`](types/visualization.md).
- `flight-route` → ```` ```dwsd.flightroute ```` — `title:`, `for:`, `bands:`,
  `triggers:`, glyph-typed `path:` edges, and a `bound-to:` layer that maps bands onto
  boards via wikilinks and the **locator** above. The old `@`-handle references
  (`@work-system#Column`) are retired. See
  [`types/flight-route.md`](types/flight-route.md).
- **any entity** (optional) → ```` ```dwsd.topology ```` — an inline **flight-level
  context map**, inferred from the org's relationships rather than authored. Keys:
  `mode:` (`infer`, the default; `declared` or `mixed` let it carry `work-systems:` and
  `contributes-to:` of its own, a sketch), `around:` (a wikilink naming the entity to center
  on; when omitted, the map centers on the entity hosting the block), and `radius:` (how
  many relationship hops the map reaches). Purely a view — it declares no relationships
  and is never part of a type's required body structure.
- **any entity** (optional) → ```` ```dwsd.orgchart ```` — the **line organization**:
  every `individual` and its `reports-to` chain, drawn top-down as a tree of person boxes.
  A person without `reports-to` is a root; a vacancy is an individual with the position in
  `role:` (the Goldcrust and Voltfeld examples name theirs `NA1`). Keys: `mode: infer`,
  `around:` (a person), `radius:` (a number, `inf`, or `{ up, down, lateral }`), and `notes:` — a note
  written on a box, naming it with a bare wikilink. Nothing else is listed in the fence:
  rename a file or move a `reports-to`, and the chart follows.
- **any entity** (optional) → ```` ```dwsd.units ```` — the **unit structure**: every
  `unit` (work systems included) nested by its **first** `member-of`; a unit without
  `member-of` is a root. `layout: nested` (default) draws children inside the parent box,
  `layout: tree` the same containment as a tree; each box wears its `unit-type` values as
  chips, so a `[team, work-system]` is told from a plain `team` at a glance. `shape: box`
  (default) or `shape: circle` — round units, for an organization that sees itself in
  circles; a reader that cannot draw circles in a layout draws boxes there (since format
  1.5.0). Units only —
  no people (that is the org chart), no flow between work systems (that is the topology).
  Same `mode:` / `around:` / `radius:` / `notes:` keys as the org chart.
- **any entity** (optional) → ```` ```dwsd.change-trail ```` — the **change trail**: the
  org's change entities as one network, left to right — signal → insight → driver →
  proposal → decision record → agreement, one rung back along `derived-from` (an agreement
  may derive from the proposal directly) — and where each agreement **lands**: the units
  and work systems it names in `for-domain` or in a bare `agreement-of` (a board position
  or a role does not count). A signal or insight that `observes` a decision record or an
  agreement draws a **loop-back**. An entity nothing derives from yet is an **open end**
  and shows its next step; agreements are never open, and a `status` of `declined`,
  `rejected`, `withdrawn` or `superseded` closes an entity. `created_at` (fallback `date:`)
  dates each entry. Keys: `around:` (a wikilink, or `self` — the entity whose file hosts
  the fence), `show:` (`all`, the default, `open` or `recent`) and `radius:` (a number or
  `inf`); an empty body is the whole trail. With `around:` the trail keeps that entity's own
  line: back along `derived-from` to the signals, forward to what derives from it and where
  that lands. A decision record carries one this way (`around: self`), so its file shows
  where the decision came from and where its agreements apply. Around a unit or work
  system, the trail starts from the change entities scoped to it — `for-domain` on a
  driver, proposal, decision record or agreement, `observes` on a signal or insight — and
  follows each one's line; an entity scoped to a role does not count here.

  A change trail fence may also hold **entries of its own**, chosen by `mode:` — `infer`
  (the default) draws the organization's trail and ignores entries; `mixed` lays
  `entries:` over it; `declared` draws only `entries:`, a sketch that needs no organization.
  **Brackets point outward**, here as everywhere in the format: `[[…]]` is a file, a bare
  name is something in the same fence. So each item is one of two kinds:

  - **an inline entry** — a mapping whose `name` is bare: a change entity defined right in
    the fence. It carries the frontmatter keys of its `type`, spelled and formatted as the
    file would carry them (`type: insight`, `type: organizational-decision-record`, no short
    forms; `derived-from`, `observes`, `status`, `created_at`, …); `name` stands for the
    file name.
  - **a reference** — `- "[[Name]]"`, or a mapping whose `name` is a wikilink: the file is
    the definition, so a reference carries none of its frontmatter keys.

  A link value inside the fence says by its form where its target lives:
  `derived-from: hh` is the inline entry `hh` of the same fence, `derived-from: "[[hh]]"`
  the file. A file never holds a bare name — an inline entry moved out into a file takes
  its frontmatter keys along, its inline ancestors along `derived-from` move out with it,
  and the fence's bare references to it gain brackets. Either kind of item may also carry
  **annotations**, which exist only in the fence: `delta: add` or `delta: remove` marks what
  a change would add or take away (`remove` on a reference: "going away"). Annotations are
  set on purpose; an inline entry needs none.

  ```yaml
  mode: mixed
  entries:
    - name: Swap times differ per hub
      type: insight
      derived-from: "[[Late Swaps at Hub North]]"
    - name: One swap standard
      type: driver
      derived-from: Swap times differ per hub
    - name: "[[Weekly Swap Review]]"
      delta: remove
  ```

  Inline entries live only in their fence: no other view, backlink or graph sees them —
  the organization is the files.

The topology, org chart and units view are **annotated from the entity files**, never
from the fence: a
signal or insight that `observes` a person or unit pins on that box; an interaction,
agreement or AI agent whose locator names an entity shows on it (a unit that is also a work
system shows the marker on its unit box *and* its topology node); an entity scoped
`for-domain` to a role reaches the box of every keeper of that role — one hop; one scoped
to a plain unit shows on that unit's box in the units view. They declare
no relationships and are never part of a type's required body structure. All four take
`around:` as described in [Anchors and around](#anchors-and-around); `focus:` is its earlier
name and is still read as an alias — when both are written, `around:` wins. ⚠ **Preliminary**
— the key sets of the four inferred views may still change.

**Fence ids.** Any of the six fences may carry an id after its tag:
```` ```dwsd.board id=intake ````. The id names the diagram within its file, so a mark or an
address that points at it survives when other diagrams are inserted, moved or removed
around it. `id=` is the first and so far only attribute after the tag; the value is
kebab-case (`[a-z0-9][a-z0-9-]*`), unquoted, unique within the file, and stays as it is
when the fence's `title:` or the enclosing heading changes. The id is optional — a fence
without one is valid — and tools that create a fence should assign one. It is a plain
name, not a wikilink, and not part of the YAML, so the key sets above are unaffected; a
locator names a fence by tag and id (`#dwsd.board:intake`; see Relationship fields). Readers recognize a fence by
its tag, the first word of the info string, and ignore attributes they do not know. A
standalone view file (below) has no fence and no id; its filename names it.

**Standalone view files.** The topology, org chart and units view may also live as a
standalone file at the org root — `.dwsd-topology`, `.dwsd-orgchart`, `.dwsd-units` — holding the same YAML
without a fence (the examples keep one org chart and one units file each, e.g.
`Goldcrust Org Chart.dwsd-orgchart`). Such a file is **not an entity**: no frontmatter, no
`type:`, skipped by the entity parser — a picture of the organization, not a part of it.

## Markwhen siblings (`.mw`)

When an interaction takes place is said once, in its frontmatter: `start`, `end` and
`rrule`. A scheduled `interaction` (e.g. a recurring meeting) may also have a sibling file
with the same basename and a `.mw` extension holding a one-line
[Markwhen](https://markwhen.com) timeline entry:

```
interactions/3P Coordination.md
interactions/3P Coordination.mw
```

The `.mw` file is not an entity on its own; it is attached to the interaction. It is a
**view, derived from the frontmatter**: a tool may write it, nobody edits it by hand, and
when the two disagree the frontmatter wins.

An org folder may additionally keep **one consolidated timeline file** (e.g.
`operating-rhythm.mw`) that aggregates the sibling lines — a pragmatic workaround while
Markwhen viewers operate on a single file. It is not an entity either, and it is derived
the same way.
