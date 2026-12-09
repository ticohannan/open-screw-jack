# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Imperial first, metric in parentheses, added to a finished page.

`dual(text)` goes through markdown text and puts a metric value after every length, area, load, pressure and torque
written in inch-pound units: "24 in" -> "24 in (610 mm)", "6,080 lb" -> "6,080 lb (27.0 kN)". In a table whose column
heading ends in a unit ("height, in"), the heading becomes "height, in (mm)" and each number in the column gets its
metric value in parentheses. Values that already have a bracket after the unit are left alone, so it can be run twice.
Trade names of sizes are not dimensions and are left as sold: 2x12, 1"-8, "1-1/2 in Sch 40", "3/8 in-16".
"""
import re

_NUM = r"(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+-\d+/\d+|\d+/\d+|\d+(?:\.\d+)?)"


def _val(s):
    s = s.replace(",", "")
    if "-" in s and "/" in s:
        w, f = s.split("-"); a, b = f.split("/"); return int(w) + int(a) / int(b)
    if "/" in s:
        a, b = s.split("/"); return int(a) / int(b)
    return float(s)


def _sig(x, n=3):
    if x == 0:
        return "0"
    from math import log10, floor
    d = n - 1 - floor(log10(abs(x)))
    return f"{x:,.{max(d, 0)}f}" if d > 0 else f"{round(x, d):,.0f}"


def _mm(v):
    x = v * 25.4
    return f"{x:,.0f}" if x >= 100 else f"{x:.1f}".rstrip("0").rstrip(".")
def _kn(v): return f"{v * 4.448222:,.0f} N" if v < 225 else f"{_sig(v * 4.448222e-3)} kN"

# unit -> (metric unit for a heading, converter to a string without the unit)
_COL = {"in": ("mm", _mm), "ft": ("m", lambda v: _sig(v * 0.3048)), "lb": ("kN", lambda v: _sig(v * 4.448222e-3)),
        "kip": ("kN", lambda v: _sig(v * 4.448222)), "psf": ("kPa", lambda v: _sig(v * 0.04788026)), "psi": ("MPa", lambda v: _sig(v * 6.894757e-3)),
        "ksi": ("MPa", lambda v: _sig(v * 6.894757)), "ft-lb": ("N-m", lambda v: _sig(v * 1.355818)), "in-lb": ("N-m", lambda v: _sig(v * 0.1129848)),
        "sq in": ("cm2", lambda v: _sig(v * 6.4516)), "lb/ft": ("kg/m", lambda v: _sig(v * 1.488164))}
_DONE = r"(?! \((?:[\d.,]+(?: x [\d.,]+)*|[\d.,]+(?: / [\d.,]+)*) (?:mm|m|cm2|kN|N|kPa|MPa|N-m|kg/m)\))"      # already converted
_TAIL = _DONE + r"(?!-|\w|/|\")"       # and not part of a compound (in-lb, in/…) or a thread name
_SKIPNEXT = r"(?! (?:Sch|NPT|pipe size|nominal))"


def _inline(line):
    def dims(m):          # 4 x 6 x 3/8 in  ->  (102 x 152 x 9.5 mm)
        vals = [_val(v) for v in re.findall(_NUM, m.group(1))]
        return f"{m.group(0)} ({' x '.join(_mm(v) for v in vals)} mm)"
    line = re.sub(rf"(?<![\w.$/-])({_NUM}(?: x {_NUM})+) in\b{_TAIL}{_SKIPNEXT}", dims, line)
    rules = [(rf"(?<![\w.$/-])({_NUM}) sq in\b{_TAIL}", lambda v: f"{_sig(v * 6.4516)} cm2"),
             (rf"(?<![\w.$/x-])({_NUM}) ft-lb\b{_TAIL}", lambda v: f"{_sig(v * 1.355818)} N-m"),
             (rf"(?<![\w.$/x-])({_NUM}) in-lb\b{_TAIL}", lambda v: f"{_sig(v * 0.1129848)} N-m"),
             (rf"(?<![\w.$/-])(?<!x )({_NUM}) in\b{_TAIL}(?!\.\w){_SKIPNEXT}", lambda v: f"{_mm(v)} mm"),
             (rf"(?<![\w.$/-])({_NUM}) ft\b{_TAIL}", lambda v: f"{_sig(v * 0.3048)} m"),
             (rf"(?<![\w.$/-])(?<!/ )({_NUM}) lb\b{_TAIL}(?= (?:of|steel|each\b))", lambda v: f"{_sig(v * 0.45359237)} kg"),
             (rf"(?<![\w.$/-])(?<!/ )({_NUM}) lb\b{_TAIL}(?! \()", _kn),
             (rf"(?<![\w.$/-])({_NUM}) kip\b{_TAIL}", lambda v: f"{_sig(v * 4.448222)} kN"),
             (rf"(?<![\w.$/-])({_NUM}) psf\b{_TAIL}", lambda v: f"{_sig(v * 0.04788026)} kPa"),
             (rf"(?<![\w.$/-])({_NUM}) psi\b{_TAIL}", lambda v: f"{_sig(v * 6.894757e-3)} MPa"),
             (rf"(?<![\w.$/-])({_NUM}) ksi\b{_TAIL}", lambda v: f"{_sig(v * 6.894757)} MPa")]
    def ser(m, f, unit):      # 14,415 / 9,090 / 9,395 lb -> (64.1 / 40.4 / 41.8 kN)
        vals = [_val(v) for v in re.findall(_NUM, m.group(1))]
        return f"{m.group(0)} ({' / '.join(f(v) for v in vals)} {unit})"
    for u, (metric, f) in (("lb", _COL["lb"]), ("in", _COL["in"]), ("psf", _COL["psf"]), ("psi", _COL["psi"])):
        line = re.sub(rf"(?<![\w.$/-])({_NUM}(?: / {_NUM})+) {u}\b{_TAIL}", lambda m, f=f, metric=metric: ser(m, f, metric), line)
    for pat, f in rules:
        line = re.sub(pat, lambda m, f=f: f"{m.group(0)} ({f(_val(m.group(1)))})", line)
    return line


def _table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head = cells[0]
    for j, h in enumerate(head):
        m = re.search(r"(?:,| per| in|\() ?(sq in|ft-lb|in-lb|lb/ft|in|ft|lb|kip|psf|psi|ksi)\)?$", h)
        if not m or "(" in h[m.start():] and ")" not in h[m.start():]:
            continue
        unit = m.group(1); metric, f = _COL[unit]
        if unit == "lb" and re.search(r"weight|mass|steel, lb|lb of", h, flags=re.I):       # a weight, not a force
            metric, f = "kg", (lambda v: _sig(v * 0.45359237))
        if h.endswith(")"):
            continue
        head[j] = f"{h} ({metric})"
        for r in cells[2:]:
            if j < len(r) and re.fullmatch(_NUM, r[j].replace("*", "")):
                bold = r[j].startswith("**")
                v = r[j].replace("*", "")
                r[j] = f"{'**' if bold else ''}{v} ({f(_val(v))}){'**' if bold else ''}"
    out = ["| " + " | ".join(r) + " |" for r in cells]
    out[1] = rows[1]
    return [_inline(o) if i != 1 else o for i, o in enumerate(out)]


def dual(text):
    lines, out, i, code = text.split("\n"), [], 0, False
    while i < len(lines):
        l = lines[i]
        if l.lstrip().startswith("```"):
            code = not code
        if code or l.lstrip().startswith(("```", "![", "python ", "    ")):
            out.append(l); i += 1; continue
        if l.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[-:| ]+\|\s*$", lines[i + 1]):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            block = lines[i:j]
            out += block if re.search(r"\$|cost|price", block[0], flags=re.I) else _table(block)     # price tables name trade sizes
            i = j; continue
        out.append(_inline(l)); i += 1
    return "\n".join(out)
