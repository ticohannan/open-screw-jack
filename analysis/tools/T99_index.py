# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # T99 - Index of the shoring and repair tool pages
# Run from the repo root, after the other `analysis/tools/` scripts:  `python analysis/tools/T99_index.py`
# Writes `docs/tools/README.md` from the pages that exist.

# %%
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2] if "__file__" in globals() else pathlib.Path.cwd()
DOC = ROOT / "docs/tools"
L = ["# Shoring and repair tools", "",
     "Checks for the tools that go with the jacks when a pier-and-beam house is repaired: cribs, timber shores, needle beams, rakers, ledgers, wedges and their fasteners. "
     "Calculated, not tested. Code in `osj/tools/`, scripts in `analysis/tools/`, tables in `results/tools/`. "
     "Solid-model cases for these tools (rocker head, toe plate, wood crushing) are on [`docs/solid_cases.md`](../solid_cases.md).", "",
     "| page | what it covers |", "|---|---|"]
for p in sorted(DOC.glob("*.md")):
    if p.name != "README.md":
        t = p.read_text().splitlines()
        L.append(f"| [`{p.name}`]({p.name}) | {t[0].lstrip('# ').strip()} |")
(DOC / "README.md").write_text("\n".join(L) + "\n"); print("wrote docs/tools/README.md")
