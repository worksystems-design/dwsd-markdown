---
name: dwsd-format
description: >-
  Read, write and review DWSD organization files: the Dynamic Work Systems Design Markdown
  format (format 1.12). One file is one entity; the frontmatter `type:` decides the type;
  relationships are wikilinks. Use whenever you create, change or review files of a DWSD
  organization, or answer a question about the format.
---

# DWSD format 1.12

A DWSD organization is a folder of Markdown files. Everything you need is in the files next
to this one; read them in this order and do not rely on memory of earlier versions.

1. **`references/guide.md`** — read it first, every time. The rules, every type with its
   folder and fields, and minimal examples. Short on purpose.
2. **`references/types/<type>.md`** — open the page of the type before you write one:
   fields, relationships, body sections, a worked example, how to read it.
3. **`references/templates/<type>.md`** — a bare skeleton to start a new file from.
4. **`references/dsl/<kind>.md`** — the structure of a fenced block (a board, …): keys,
   forms, retired keys and codes, with a JSON Schema and examples in `references/dsl/<kind>/`.
5. **`references/conventions.md`** — the full rules (naming, links and locators, `same-as`,
   Live Links, the embedded fences, format versions). Look things up there when the guide
   is not enough.
6. **`references/contract.json`** — the checkable part as data: types, folders, required and
   known fields, their kinds and allowed values, and the places tools read (`managed`).

Working rules:

- Read the organization's own files first (its root README names the format version it is
  written to, and shows its language and naming).
- Write only what you know; leave fields out rather than invent values. Link only to files
  that exist or that you create in the same change.
- The file name is the entity's identity. Renaming means updating every link to it.
- Never put a token, key, password or other secret into a file.
- When what you write needs a newer format version than the README names, say so and raise
  it in the same change (conventions › Format versions); never cross a major version.
