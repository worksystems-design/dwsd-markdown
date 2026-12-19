"""Fill the generated part of each DSL page from its key list.

    python contracts/build-dsl-pages.py           # write
    python contracts/build-dsl-pages.py --check   # fail if a page differs

For every dsl/<kind>/<kind>.keys.json, the block between the markers below in
dsl/<kind>.md is rebuilt: the keys, the retired keys and the diagnostic codes. Everything
outside the markers is written by hand.
"""
import json
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent.parent
BEGIN = "<!-- generated from {name}.keys.json — do not edit by hand -->"
END = "<!-- end of generated part -->"
check = "--check" in sys.argv


def cell(v):
    if v in (None, "", []):
        return ""
    if isinstance(v, list):
        v = ", ".join(f"`{x}`" for x in v)
    return str(v).replace("|", "\\|").replace("\n", " ")


def block(k, name):
    live = [r for r in k["keys"] if not r.get("retired")]
    retired = [r for r in k["keys"] if r.get("retired")]
    out = [BEGIN.format(name=name), "", "### Keys", "",
           "| Path | Form | Required | Aliases | Codes |", "|---|---|---|---|---|"]
    for r in live:
        req = "yes" if r.get("required") else ""
        out.append(f"| `{cell(r['path'])}` | {cell(r.get('intended') or r.get('type'))} | {req} "
                   f"| {cell(r.get('aliases'))} | {cell(r.get('codes'))} |")
    if retired:
        out += ["", "### Retired keys", "",
                "Still recognized so that older files keep their meaning; write the replacement.", "",
                "| Path | Retired since | Write instead | What a reader does |", "|---|---|---|---|"]
        for r in retired:
            t = r["retired"]
            since = f"format {t['sinceFormat']}" if t.get("sinceFormat") else "before format 1.0.0" \
                if (t.get("since") or "") < "2026-10-25" else "never in a released format"
            out.append(f"| `{cell(r['path'])}` | {since} | {cell(t.get('replacedBy'))} "
                       f"| {cell(t.get('effect'))} |")
    if "locatorPaths" in k:
        out += ["", "### Locator paths", ""]
        if k["locatorPaths"]:
            out += ["What a locator may name after `#<tag>:<id-or-title>` in this fence "
                    "([conventions](../conventions.md#relationship-fields) › Which fence, which "
                    "heading); a trailing `::before` · `::in` · `::after` may follow (bare = `::in`). "
                    "`group+` stands for one or more nested groups, outer to inner.", "",
                    "| Path | Segments | Addresses |", "|---|---|---|"]
            for p in k["locatorPaths"]:
                out.append(f"| `{cell(p['path'])}` | {cell(p.get('segments'))} | {cell(p.get('addresses'))} |")
        else:
            out += ["None: a locator names the fence as a whole."]
    out += ["", "### Diagnostic codes", "",
            "The codes are part of the format; their wording is not.", "",
            "| Code | Severity | When |", "|---|---|---|"]
    for c in k["codes"]:
        out.append(f"| `{c['code']}` | {c['severity']} | {cell(c.get('trigger'))} |")
    out += ["", END]
    return "\n".join(out)


bad = []
for keys in sorted((root / "dsl").glob("*/*.keys.json")):
    name = keys.parent.name
    page = root / "dsl" / f"{name}.md"
    if not page.exists():
        bad.append(f"{page.relative_to(root)} missing")
        continue
    text = page.read_text(encoding="utf-8").replace("\r\n", "\n")
    head = BEGIN.format(name=name)
    if head not in text or END not in text:
        bad.append(f"{page.relative_to(root)}: markers missing")
        continue
    before, rest = text.split(head, 1)
    after = rest.split(END, 1)[1]
    new = before + block(json.loads(keys.read_text(encoding="utf-8")), name) + after
    if check:
        if new != text:
            bad.append(f"{page.relative_to(root)} differs from {keys.name}")
    else:
        page.write_bytes(new.encode("utf-8"))
        print(f"{page.relative_to(root)}: written")
for b in bad:
    print(b)
if check:
    print(f"dsl pages: {'ok' if not bad else f'{len(bad)} problem(s)'}")
sys.exit(1 if bad else 0)
