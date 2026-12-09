# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Imperial-first text with the metric value in parentheses, for the tool pages (small forces and decimal inches,
which `osj.kit.inch` and `osj.kit.lbf` round too coarsely)."""


def lb(x):
    return f"{x:,.0f} lb ({x * 4.448222:,.0f} N)" if abs(x) < 1000 else f"{x:,.0f} lb ({x * 4.448222e-3:.1f} kN)"


def din(x, nd=3):
    return f"{x:.{nd}f} in ({x * 25.4:.{max(nd - 1, 1)}f} mm)"
