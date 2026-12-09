# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Add metric values in parentheses to hand-written pages:  python tools/dual_units.py README.md docs/methods.md
Safe to run again: values that already have their bracket are left alone (osj/units.py)."""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from osj.units import dual
for f in sys.argv[1:]:
    p = pathlib.Path(f); t = p.read_text(); d = dual(t)
    if d != t:
        p.write_text(d)
    print(f"{f}: {sum(a != b for a, b in zip(t.splitlines(), d.splitlines()))} lines changed")
