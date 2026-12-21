# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Make notebooks/ from the scripts in analysis/ (and notebooks/tools/ from analysis/tools/). Run from the repo root:  python tools/make_notebooks.py [--no-run]

Every script becomes a notebook (jupytext). The quick ones are also run, so they are stored with their printed
tables; the others are stored without outputs. Notebooks are never edited by hand."""
import sys, pathlib, subprocess, time
ROOT = pathlib.Path(__file__).resolve().parents[1]
QUICK = ["01_hand_checks", "04_cross_checks", "17_coring_cup", "19_site_kit", "20_solid_cases", "21_head_options", "22_guide", "23_evidence"]     # seconds each, no solver
SLOW_TOOLS = ["T14_crib_blocks"]                                     # minutes: stored without outputs, like the solver scripts
(ROOT / "notebooks/tools").mkdir(exist_ok=True)
for s in sorted((ROOT / "analysis").glob("[0-9][0-9]_*.py")) + sorted((ROOT / "analysis/tools").glob("T[0-9][0-9]_*.py")):
    out = ROOT / "notebooks" / ("tools/" if s.parent.name == "tools" else "") / (s.stem + ".ipynb")
    subprocess.run([sys.executable, "-m", "jupytext", "--to", "ipynb", "--output", str(out), str(s)], check=True, capture_output=True)
    if (s.stem in QUICK or (s.parent.name == "tools" and s.stem not in SLOW_TOOLS)) and "--no-run" not in sys.argv:      # the other tool scripts are all quick
        import nbformat
        from nbclient import NotebookClient
        t = time.time(); nb = nbformat.read(out, as_version=4)
        NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}}).execute()
        nbformat.write(nb, out); print(f"{s.stem}: run in {time.time() - t:.0f} s")
    else:
        print(f"{s.stem}: converted")
