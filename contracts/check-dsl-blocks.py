"""Check every DSL block in the repo against its schema in dsl/.

Run from the repo root: python contracts/check-dsl-blocks.py
Reads the dsl map of the newest contract (fence tag, schema per DSL) and validates
- each fenced block with a DSL tag and each *.dwsd-<kind> file in the examples, the type pages,
  conventions.md, README.md and the dsl/ pages (templates are left out: they hold placeholders);
- each conformance case that names a schema verdict in its manifest.json, against that verdict.
Blocks are read as YAML 1.2 (core schema), as the schemas say: `on:` is a string key there,
not the boolean PyYAML would make of it. Needs jsonschema and ruamel.yaml; exits 2 without them.
Exits 1 and lists each block that breaks its schema.
"""
import json
import pathlib
import re
import sys

try:
    import jsonschema
    from ruamel.yaml import YAML
except ImportError as e:
    print(f"check-dsl-blocks: skipped, {e.name} is not installed (pip install jsonschema ruamel.yaml)")
    sys.exit(2)

root = pathlib.Path(__file__).resolve().parent.parent
contracts = sorted((root / "contracts").glob("*.json"),
                   key=lambda p: tuple(int(n) for n in p.stem.split(".")))
dsl = json.loads(contracts[-1].read_text(encoding="utf-8")).get("dsl", {})
yaml = YAML(typ="safe", pure=True)

validators = {kind: jsonschema.Draft202012Validator(
                  json.loads((root / d["schema"]).read_text(encoding="utf-8")))
              for kind, d in dsl.items()}
by_tag = {d["tag"]: kind for kind, d in dsl.items()}
by_ext = {".dwsd-" + d["tag"].split(".", 1)[1]: kind for kind, d in dsl.items()}

FENCE = re.compile(r"^(`{3,}|~{3,})[ \t]*([\w.\-]+)[^\n]*\n(.*?)^\1[ \t]*$", re.M | re.S)


def verdict(kind, text):
    """'pass', or the list of problems."""
    try:
        data = yaml.load(text)
    except Exception as e:  # a YAML error is a schema fail
        return [f"not YAML: {str(e).splitlines()[0]}"]
    errors = sorted(validators[kind].iter_errors(data), key=lambda e: list(e.path))
    if not errors:
        return "pass"
    return [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message[:160]}" for e in errors]


def sources():
    files = [root / "README.md", root / "conventions.md"]
    files += sorted((root / "types").glob("*.md")) + sorted((root / "dsl").glob("*.md"))
    files += sorted(p for p in (root / "examples").rglob("*") if p.is_file())
    for p in files:
        if p.suffix == ".md":
            for m in FENCE.finditer(p.read_text(encoding="utf-8")):
                if m.group(2) in by_tag:
                    line = p.read_text(encoding="utf-8")[:m.start()].count("\n") + 1
                    yield p, line, by_tag[m.group(2)], m.group(3)
        elif p.suffix in by_ext:
            yield p, 1, by_ext[p.suffix], p.read_text(encoding="utf-8")


problems, blocks, cases = [], 0, 0
for path, line, kind, text in sources():
    blocks += 1
    v = verdict(kind, text)
    if v != "pass":
        rel = path.relative_to(root).as_posix()
        problems += [f"{rel}:{line} ({kind}) {p}" for p in v]

for kind, d in dsl.items():
    manifest = root / pathlib.Path(d["schema"]).parent / "conformance" / "manifest.json"
    if not manifest.exists():
        continue
    m = json.loads(manifest.read_text(encoding="utf-8"))
    for case in m.get("valid", []) + m.get("invalid", []):
        if "schema" not in case:
            continue
        cases += 1
        got = "pass" if verdict(kind, (manifest.parent / case["file"]).read_text(encoding="utf-8")) == "pass" else "fail"
        if got != case["schema"]:
            problems.append(f"{manifest.parent.relative_to(root).as_posix()}/{case['file']}: "
                            f"manifest says schema {case['schema']}, validation gives {got}")

for p in problems:
    print(p)
print(f"dsl blocks: {blocks} blocks, {cases} conformance cases, "
      f"{'ok' if not problems else f'{len(problems)} problem(s)'}")
sys.exit(1 if problems else 0)
