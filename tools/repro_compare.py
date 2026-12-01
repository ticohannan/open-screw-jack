# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Compare the tables of a fresh run against the published ones.

    python tools/repro_compare.py <published repo> <fresh repo> [--tol 0.02] [--out report.md]

For every CSV in results/tables/ of both trees, rows are matched on the text columns and on the columns that name a
mesh, a load or a height; every other numeric column is compared. A row of the published table with no partner in the
fresh run (a finer mesh that the default run does not make) is counted, not compared; a table in which no row finds
its partner is reported as "no rows matched" and counted with the differing ones. Columns that describe the run and
not the result (SKIP: node counts, counts of loads the solver did not finish) are not compared."""
import sys, re, pathlib
import pandas as pd
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
ref, new = (pathlib.Path(a) / "results" / "tables" for a in args[:2])
tol = float(sys.argv[sys.argv.index("--tol") + 1]) if "--tol" in sys.argv else 0.02
out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
SKIP = re.compile(r"(^nodes$|^elements$|^loads_without_answer$|^contact_faces$|^finished$|seconds|_s$)")
KEY = re.compile(r"(mesh|_h_in$|factor|^load_lb$|height|^plate_h|^variant$|^design$|^case$|^key$)")
L = ["# Fresh run against the published tables", "", f"Tolerance {tol:.0%} on each compared number.", "",
     "| table | rows published | rows fresh | rows matched | numbers off | worst column | worst difference |", "|---|---|---|---|---|---|---|"]
bad = 0
for f in sorted(ref.glob("*.csv")):
    g = new / f.name
    if not g.exists():
        L.append(f"| {f.name} | | missing | | | | |"); bad += 1; continue
    try:
        a, b = pd.read_csv(f), pd.read_csv(g)
    except Exception as e:  # noqa: BLE001
        L.append(f"| {f.name} | unreadable: {e} | | | | | |"); continue
    if list(a.columns) != list(b.columns):
        L.append(f"| {f.name} | {len(a)} | {len(b)} | columns differ | | | |"); bad += 1; continue
    keys = [c for c in a.columns if a[c].dtype == object or KEY.search(c)]
    vals = [c for c in a.columns if c not in keys and pd.api.types.is_numeric_dtype(a[c]) and not SKIP.search(c)]
    if keys:
        a2, b2 = a.drop_duplicates(keys), b.drop_duplicates(keys)
        for c in keys:
            if pd.api.types.is_numeric_dtype(a2[c]):
                a2 = a2.assign(**{c: a2[c].round(6)}); b2 = b2.assign(**{c: b2[c].round(6)})
        m = a2.merge(b2, on=keys, suffixes=("_ref", "_new"))
    else:
        n = min(len(a), len(b)); m = a.iloc[:n].add_suffix("_ref").join(b.iloc[:n].add_suffix("_new"))
    worst, wc, off = 0.0, "", 0
    for c in vals:
        r, n_ = m[f"{c}_ref"].astype(float), m[f"{c}_new"].astype(float)
        d = (n_ - r).abs() / (r.abs() + 1e-9 * (1 + r.abs().max() if len(r) else 1))
        d = d.where(~(r.isna() & n_.isna()), 0.0).fillna(np.inf)
        off += int((d > tol).sum())
        if len(d) and d.max() > worst:
            worst, wc = float(d.max()), c
    if keys and len(a) and len(b) and not len(m):
        L.append(f"| {f.name} | {len(a)} | {len(b)} | 0 | no rows matched | | |"); bad += 1; continue
    bad += off > 0
    L.append(f"| {f.name} | {len(a)} | {len(b)} | {len(m)} | {off} | {wc if off else ''} | {'' if not off else ('new or missing value' if np.isinf(worst) else f'{worst:.1%}')} |")
L += ["", f"{bad} tables with differences beyond the tolerance, missing, with different columns, or with no rows matched.", ""]
text = "\n".join(L)
print(text)
if out:
    pathlib.Path(out).write_text(text, encoding="utf-8")
