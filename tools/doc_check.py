# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Checks that keep the pages consistent. Run from the repo root:  python tools/doc_check.py [--strict]

Errors (exit 1 with --strict):
  E1  a page names a pad, packer, crib or the coring press without linking the page that defines it
  E2  a source tag [TAG] used on a page is not in docs/bibliography.md
  E3  a script in analysis/ is missing from the README's Reproduce list
  E5  a suggested build or a tool page has no entry in docs/evidence.md, or an entry in osj/evidence.py is incomplete
  E4  a page on the dual-unit list has a length, load or pressure in imperial units with no metric value on the line
Warnings:
  W1  a script in analysis/ has no notebook in notebooks/
  W2  dated addenda in docs/methods.md (history belongs in its changelog section)
  W3  lines with imperial units and no metric value, per page not yet on the dual-unit list
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = sorted((ROOT / "docs").glob("*.md")) + sorted((ROOT / "docs/portfolio").glob("*.md")) + sorted((ROOT / "docs/tools").glob("*.md")) + [ROOT / "README.md"]
DUAL = {"docs/site_kit.md", "docs/coring_press.md", "docs/geotech.md"}                 # pages already converted; add a page here when it is done
DEFINED = {"docs/site_kit.md": r"\b(pad A|pad B|packer|crib)\b", "docs/coring_press.md": r"\bcoring (press|cup)\b"}
IMP = re.compile(r"\d\s?(in|ft|lb|psf|psi|kip|ft-lb|in-lb)\b(?!-)")
MET = re.compile(r"\d\s?(mm|cm|m|kN|N|kPa|MPa|N-m|kg)\b")
errors, warns = [], []
rel = lambda p: p.relative_to(ROOT).as_posix()

bib = (ROOT / "docs/bibliography.md").read_text()
tags = set(re.findall(r"^\| ([A-Z][A-Z0-9-]+) \|", bib, flags=re.M)) | set(re.findall(r"\[([A-Z][A-Z0-9-]{2,})\]", bib))
sys.path.insert(0, str(ROOT))
from osj import designs as _dz
KEYS = set(_dz.BY_KEY)                                              # design names in parentheses are links, not sources
MUST_LINK = {"docs/low_clearance.md", "docs/coring_press.md", "docs/site_kit.md", "docs/portfolio/X1.md", "docs/portfolio/X2.md", "README.md"}
for p in DOCS:
    t = p.read_text(); r = rel(p)
    for target, pat in DEFINED.items():
        if r != target and re.search(pat, t, flags=re.I) and pathlib.Path(target).name not in t:
            (errors if r in MUST_LINK else warns).append(f"E1 {r}: names a piece defined in {target} without linking it")
    if r != "docs/bibliography.md":
        for tag in set(re.findall(r"\[([A-Z][A-Z0-9-]{2,})\]", t)):
            if tag not in tags and tag not in KEYS and f"[{tag}](" not in t:
                errors.append(f"E2 {r}: [{tag}] is not in docs/bibliography.md")
    bad = [l for l in t.splitlines() if IMP.search(l) and not MET.search(l) and not l.lstrip().startswith(("```", "![", "python "))
           and not re.search(r"\| \d+\.\d\d \|", l)]                  # rows of a price table name what to buy (trade sizes)
    if r in DUAL:
        errors += [f"E4 {r}: no metric value: {l[:90]}" for l in bad]
    elif bad and p.parent.name != "portfolio":
        warns.append(f"W3 {r}: {len(bad)} lines with imperial units only")

evp = ROOT / "docs/evidence.md"                                       # E5: every suggested build and every tool page has its evidence entry
if evp.exists():
    evt = evp.read_text()
    guide = (ROOT / "docs/guide.md").read_text() if (ROOT / "docs/guide.md").exists() else ""
    for k in sorted(set(re.findall(r"\[([A-Z0-9-]+)\]\(portfolio/\1\.md\)", guide))):
        if f"### {k}:" not in evt:
            errors.append(f"E5 docs/evidence.md: build {k} is on docs/guide.md and has no section here (analysis/23_evidence.py BUILDS)")
    for tp in sorted((ROOT / "docs/tools").glob("*.md")):
        if tp.name != "README.md" and f"tools/{tp.name}" not in evt:
            errors.append(f"E5 docs/evidence.md: docs/tools/{tp.name} has no row here (osj/evidence.py TOOLS)")
    from osj import evidence as _ev
    for c in _ev.C:
        for k in ("question", "how", "assumes", "missing", "tables", "page"):
            if not c.get(k):
                errors.append(f"E5 osj/evidence.py: consideration {c.get('id')} has no '{k}'")
    for h in _ev.HISTORY:
        if not all(h.get(k) for k in ("date", "item", "kind", "was", "now", "why", "page")):
            errors.append(f"E5 osj/evidence.py: HISTORY entry {h.get('date')} {h.get('item')} is incomplete")
readme = (ROOT / "README.md").read_text()
for s in sorted((ROOT / "analysis").glob("[0-9][0-9]_*.py")):
    if f"analysis/{s.name}" not in readme:
        errors.append(f"E3 README.md: analysis/{s.name} is not in the Reproduce list")
    if not (ROOT / "notebooks" / (s.stem + ".ipynb")).exists():
        warns.append(f"W1 notebooks/{s.stem}.ipynb is missing")
for s in sorted((ROOT / "analysis/tools").glob("T[0-9][0-9]_*.py")):
    if f"analysis/tools/{s.name}" not in readme:
        errors.append(f"E3 README.md: analysis/tools/{s.name} is not in the Reproduce list")
    if not (ROOT / "notebooks/tools" / (s.stem + ".ipynb")).exists():
        warns.append(f"W1 notebooks/tools/{s.stem}.ipynb is missing")
n_add = len(re.findall(r"^## Addendum", (ROOT / "docs/methods.md").read_text(), flags=re.M))
if n_add:
    warns.append(f"W2 docs/methods.md: {n_add} dated addenda")

for w in warns: print("warn ", w)
for e in errors: print("ERROR", e)
print(f"doc_check: {len(errors)} errors, {len(warns)} warnings")
sys.exit(1 if errors and "--strict" in sys.argv else 0)
