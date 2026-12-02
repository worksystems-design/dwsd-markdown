"""Build the host-neutral dwsd-format skill: portable/dwsd-format/.

    python contracts/build-portable-skill.py           # write it for the newest contract
    python contracts/build-portable-skill.py --check   # fail if the committed copy differs

For hosts that serve skills without this repo or a plugin (for example skills over MCP).
SKILL.md is written here; everything under references/ is copied from the spec, so there is
one source: contracts/<version>.guide.md and .json, conventions.md, types/, templates/.
The relative links between those files keep working because the layout is the same.
"""
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent.parent
cdir = root / "contracts"
out = root / "portable" / "dwsd-format"
check = "--check" in sys.argv

contracts = sorted(cdir.glob("*.json"), key=lambda p: tuple(int(n) for n in p.stem.split(".")))
version = contracts[-1].stem

SKILL = f"""---
name: dwsd-format
description: >-
  Read, write and review DWSD organization files: the Dynamic Work Systems Design Markdown
  format (format {version}). One file is one entity; the frontmatter `type:` decides the type;
  relationships are wikilinks. Use whenever you create, change or review files of a DWSD
  organization, or answer a question about the format.
---

# DWSD format {version}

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
"""


def files():
    yield "SKILL.md", SKILL.encode("utf-8")
    yield "references/guide.md", (cdir / f"{version}.guide.md").read_bytes()
    yield "references/contract.json", (cdir / f"{version}.json").read_bytes()
    yield "references/conventions.md", (root / "conventions.md").read_bytes()
    for sub in ("types", "templates"):
        for p in sorted((root / sub).glob("*")):
            if p.is_file():
                yield f"references/{sub}/{p.name}", p.read_bytes()
    if (root / "dsl").exists():
        for p in sorted((root / "dsl").rglob("*")):
            if p.is_file():
                yield f"references/{p.relative_to(root).as_posix()}", p.read_bytes()


def norm(b):
    return b.replace(b"\r\n", b"\n")


wanted = {k: norm(v) for k, v in files()}
if check:
    have = {p.relative_to(out).as_posix(): norm(p.read_bytes()) for p in out.rglob("*") if p.is_file()} if out.exists() else {}
    bad = sorted(set(wanted) ^ set(have)) + sorted(k for k in wanted if k in have and wanted[k] != have[k])
    print(f"portable/dwsd-format: {'ok' if not bad else 'differs: ' + ', '.join(bad[:8])} ({len(wanted)} files)")
    sys.exit(0 if not bad else 1)

if out.exists():
    for p in sorted(out.rglob("*"), reverse=True):
        p.unlink() if p.is_file() else p.rmdir()
for rel, data in wanted.items():
    target = out / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
print(f"portable/dwsd-format: {len(wanted)} files for format {version}, "
      f"{sum(len(v) for v in wanted.values())} bytes")
