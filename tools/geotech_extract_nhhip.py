# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Read the boring data of four NHHIP geotechnical reports (downtown Houston) from their text layers.

Run from the repo root (about 5 min):  python tools/geotech_extract_nhhip.py
Reads, from data/geotech/txdot/:
  G139-22E_St_Emanuel_GDR_Final_R1.pdf                 St. Emanuel St outfall, 2024 (Aviles; reprints 3 Gorrondona logs)
  uprr-houston-sub2-draft-geotech-report-03-15-2024.pdf  UPRR Houston Subdivision 2 at IH 10, 2024 (PSI; reprints Fugro logs)
  uprr-west-belt-line-draft-geotech-report-03-25-2024.pdf UPRR West Belt at IH 10, 2024 (PSI; reprints Fugro logs)
  i45-seg3-final-geotech-report-csj-0500-08-001.pdf    I-45 Segment 3, 2018 (HVJ), 1,817 pages, not kept in the repo:
      download it from the link in data/geotech/README.md to rerun its part; without it the rows already in the CSVs are kept.
Writes data/geotech/nhhip_borings.csv and data/geotech/nhhip_samples.csv.

WinCore logs (St. Emanuel, UPRR) are read word by word: the columns are placed from each page's own header words
(Lateral, Deviator, MC, LL, PI, Den.), and depth from the page's depth ticks (a straight-line fit, good to about 1 ft).
Fill thickness is the depth to the first stratum line below the last stratum described as fill. The Segment 3 samples
come from its laboratory summary (Appendix C-1), its locations and water from Tables 2-1 to 2-3, and its fill from
the first page of each log: the text layer where there is one, OCR of a 200 dpi image where the page is a scan.
"""
import re, csv, pathlib, sys, subprocess, tempfile
import numpy as np
import pdfplumber

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "data/geotech/txdot"
OUT = ROOT / "data/geotech"
SE = SRC / "G139-22E_St_Emanuel_GDR_Final_R1.pdf"
UP2 = SRC / "uprr-houston-sub2-draft-geotech-report-03-15-2024.pdf"
UPWB = SRC / "uprr-west-belt-line-draft-geotech-report-03-25-2024.pdf"
SEG3 = SRC / "i45-seg3-final-geotech-report-csj-0500-08-001.pdf"
B_COLS = ["tag", "boring", "crs", "x", "y", "ground_elev_ft", "depth_ft", "fill_ft", "fill_source", "water_ft", "water_note", "loc_note"]
S_COLS = ["tag", "boring", "page", "depth_ft", "MC", "LL", "PI", "wet_den", "lat_press", "deviator", "pp_tsf", "p200", "source"]
FAULTS = []        # faults found in the sources, written to nhhip_checks.csv for the page to state
NUM = re.compile(r"-?\d+(?:\.\d+)?")
UNUM = re.compile(r"\d+(?:\.\d+)?")


# ---------------------------------------------------------------- WinCore log pages
def mid(w):
    return (w["top"] + w["bottom"]) / 2


def depth_fit(words, x_max):
    """Depth ticks: integers running down one column (every 5 ft, or every 2 ft on short logs), left of x_max.
    Returns (k, b) with depth = k*y + b, from the column whose numbers lie on a straight line with the most points."""
    cand = [w for w in words if re.fullmatch(r"\d{1,3}", w["text"]) and w["x1"] < x_max and w["top"] > 140 and w["top"] < 700]
    best = None
    for x in sorted({round(w["x1"]) for w in cand}):
        g = [w for w in cand if abs(w["x1"] - x) < 3]
        if len(g) < 3:
            continue
        d = np.array([float(w["text"]) for w in g]); y = np.array([mid(w) for w in g])
        if len(set(d)) < 3:
            continue
        k, b = np.polyfit(y, d, 1)
        r = np.abs(k * y + b - d).max()
        if k > 0 and r < 0.6 and (best is None or len(g) > best[0]):
            best = (len(g), k, b)
    return None if best is None else best[1:]


def remark_values(text):
    out = {}
    if (m := re.search(r"(?:\bP|PP|HP)\s*[=:]\s*([\d.]+)(\+?)", text)):
        out["pp_tsf"] = m.group(1).rstrip(".") + m.group(2)
    if (m := re.search(r"-#?200\s*[=:]\s*([\d.]+)\s*%", text)) or (m := re.search(r"No\.\s*200 Sieve:\s*([\d.]+)%", text)):
        out["p200"] = m.group(1)
    return out


def wincore_page(page):
    """One WinCore log page: header fields, sample rows, stratum lines and fill words, remarks."""
    words = page.extract_words(x_tolerance=1.5)        # the default joins close columns ("100" "77" read as "10077")
    head = {w["text"]: w for w in words if w["top"] < 160}
    if not all(k in head for k in ("Lateral", "Deviator", "MC", "LL", "PI", "Den.", "Strata")):
        return None
    txt = page.extract_text() or ""
    hole = re.search(r"Hole\s+(\S+)", txt)
    elev = re.search(r"Grnd\. Elev\.\s+(-?[\d.]+)", txt)
    fit = depth_fit(words, head["Strata"]["x0"] - 40)
    if hole is None or fit is None:
        return None
    k, b = fit
    ylo = max(w["bottom"] for w in words if w["text"] in ("(psi)", "(pcf)") and w["top"] < 160) + 3
    yhi = min([w["top"] for w in words if w["text"] == "Remarks:"] + [700]) - 2
    xl, xd, xm, xll, xpi, xden = (head[c]["x0"] for c in ("Lateral", "Deviator", "MC", "LL", "PI", "Den."))
    cols = [("lat_press", xl - 6, xd - 2), ("deviator", xd - 2, xm - 3), ("MC", xm - 3, xll - 3), ("LL", xll - 3, xpi - 3),
            ("PI", xpi - 3, xden - 3), ("wet_den", xden - 3, xden + 24)]
    lines = {}
    for w in words:
        if w["x0"] > xl - 8 and ylo < w["top"] < yhi:
            lines.setdefault(round(mid(w) / 3), []).append(w)
    rows = []
    for ws in lines.values():
        ws.sort(key=lambda w: w["x0"])
        rec = {c: "" for c in S_COLS[4:12]}
        rest = []
        for w in ws:
            col = next((c for c, a, z in cols if a <= w["x0"] < z and UNUM.fullmatch(w["text"])), None)
            if col and not rec[col]:
                rec[col] = w["text"]
            else:
                rest.append(w["text"])
        rec.update(remark_values(" ".join(rest)))
        if rec["LL"] == "0":                                  # non-plastic, written as 0 / 0
            rec["LL"] = ""
        if any(rec[c] for c in ("MC", "LL", "PI", "deviator", "pp_tsf")):
            rec["depth_ft"] = round(k * np.mean([mid(w) for w in ws]) + b, 1)
            rows.append(rec)
    xe = head.get("Elev.", {"x0": 0})["x0"]
    marks = sorted((mid(w), float(w["text"])) for w in words
                   if re.fullmatch(r"-?\d*\.\d", w["text"]) and xe - 22 < w["x0"] < xe + 20 and ylo - 12 < w["top"] < yhi)
    fw = [w for w in words if re.search(r"(?i)\bfill\b", w["text"]) and w["x0"] < xl - 8 and ylo - 12 < w["top"] < yhi]
    fills = [mid(w) for w in fw]
    ctx = fill_context(words, fw, head["Strata"]["x0"] - 80, xl - 8)
    rem = re.search(r"Remarks:(.*?)(?:Any ground water|The ground water elevation|$)", txt, flags=re.S)
    return dict(hole=hole.group(1), elev=float(elev.group(1)) if elev else None, rows=rows, marks=marks, fills=fills, ctx=ctx,
                remark=" ".join(rem.group(1).split()) if rem else "")


def fill_context(words, fill_words, x_lo, x_hi):
    """For each word that says fill: the rest of its line, then the next line, of the stratum column."""
    out = []
    for f in fill_words:
        y = mid(f)
        l1 = sorted((w for w in words if abs(mid(w) - y) < 4 and f["x0"] <= w["x0"] < x_hi), key=lambda w: w["x0"])
        l2 = sorted((w for w in words if 6 < mid(w) - y < 16 and x_lo <= w["x0"] < x_hi), key=lambda w: w["x0"])
        out.append(" ".join(w["text"] for w in l1 + l2))
    return out


def fill_from(marks, fills, elev, context=()):
    """Depth to the bottom of the lowest fill on a first log page (0 when nothing says fill). A stratum named fill counts
    to its bottom line; a stratum that only says "fill at A'-B'" counts to B."""
    if not fills or elev is None:
        return 0.0
    spans = [float(b) for c in context for a, b in re.findall(r"(?i)fill (?:at|from) (\d+)\s*['’]?\s*[-–]\s*(\d+)\s*['’\"]", c)]
    named = [c for c in context if re.search(r"(?i)(^|\s)\[?fill[\]:,]", c)]
    if spans and not named:
        return max(spans)
    below = [e for y, e in marks if y > max(fills) + 2]
    return round(elev - below[0], 1) if below else np.nan


def water_from(rem):
    r = rem.replace("’", "'")
    fif = re.search(r"([\d.]+)\s*(?:'|ft|feet)?\s*after 15 min", r)
    dur = re.search(r"encountered at a depth of\s*([\d.]+)", r)
    if fif:
        return float(fif.group(1).rstrip(".")), "15 min after drilling"
    if dur:
        return float(dur.group(1).rstrip(".")), "during drilling"
    if re.search(r"(?i)wet rotary started", r):
        return np.nan, "wet rotary before water was met; not read"
    if re.search(r"(?i)not encountered|dry", r):
        return np.nan, "dry during drilling"
    return np.nan, "not stated"


def read_wincore(path, tag, pages=None):
    holes = {}
    with pdfplumber.open(path, pages=pages) as pdf:
        for page in pdf.pages:
            r = wincore_page(page)
            page.flush_cache()
            if r is None:
                continue
            h = holes.setdefault(r["hole"], dict(elev=r["elev"], rows=[], fill=None, remark=r["remark"], pages=[]))
            h["pages"].append(page.page_number)
            if h["fill"] is None:
                h["fill"] = fill_from(r["marks"], r["fills"], r["elev"], r["ctx"])
            for row in r["rows"]:
                h["rows"].append(dict(tag=tag, boring=r["hole"], page=page.page_number, source="log text layer", **row))
    return holes


# ---------------------------------------------------------------- St. Emanuel GDR (Aviles 2024)
def sta_ft(s):
    a, b = s.split("+")
    return int(a) * 100 + float(b)


# Table 7 of the report (read by hand): water in the borings whose logs give none in their remarks, and the
# piezometers' readings; the latest piezometer reading (3/8/2024) is used where there is one.
SE_WATER = {"RW-070": (28.5, "during drilling (2018)"), "RW-071": (20.5, "during drilling (2018)"), "RW-072": (32.2, "during drilling (2018)"),
            "B-59": (26.0, "during drilling (2018)"), "B-45": (21.9, "during drilling (2018)"),
            "AST-55": (15.8, "piezometer PZ-4, 3/8/2024 (21.3 ft 15 min after drilling)"),
            "AST-62": (19.2, "piezometer PZ-5, 3/8/2024 (17 ft 15 min after drilling)"),
            "AST-67": (17.8, "piezometer PZ-6, 3/8/2024 (18.1 ft 15 min after drilling)")}
SE_ELEV = {"B-59": 46.65, "B-45": 42.20}
def st_emanuel():
    holes = read_wincore(SE, "TXDOT-3B")
    with pdfplumber.open(SE, pages=[6, 7]) as pdf:
        t = "\n".join(p.extract_text() for p in pdf.pages)
    surv = {m[0]: m[1:] for m in re.findall(r"(A[CS][PT]-\d+)\s+(\d{8}\.\d+)\s+(\d{7}\.\d+)\s+([\d.]+)\s+(\d+\+[\d.]+)\s+([\d.]+)’\s+(RT|LT)", t)}
    # St. Emanuel baseline from the surveyed borings: station along a line, offset to the right positive
    st = np.array([sta_ft(v[3]) for v in surv.values()])
    off = np.array([float(v[4]) * (1 if v[5] == "RT" else -1) for v in surv.values()])
    N = np.array([float(v[0]) for v in surv.values()]); E = np.array([float(v[1]) for v in surv.values()])
    A = np.c_[np.ones_like(st), st, off]
    cN, cE = np.linalg.lstsq(A, N, rcond=None)[0], np.linalg.lstsq(A, E, rcond=None)[0]
    res = np.hypot(A @ cN - N, A @ cE - E).max()
    place = lambda s, o: (float(np.array([1, s, o]) @ cE), float(np.array([1, s, o]) @ cN))
    bor, smp = [], []
    for h, v in surv.items():
        d = holes.get(h)
        w = SE_WATER.get(h) or (water_from(d["remark"]) if d else (np.nan, ""))
        bor.append(dict(tag="TXDOT-3B", boring=h, crs=2278, x=v[1], y=v[0], ground_elev_ft=v[2], depth_ft="", fill_ft=d["fill"] if d else "",
                        fill_source="log text layer", water_ft=w[0], water_note=w[1], loc_note="surveyed (Table 2)"))
    # Gorrondona RW-070 to RW-072 (2018, reprinted): RW-072 has a St. Emanuel station; the other two are 212 and 354 ft
    # back along the parallel SH 288 baseline. Fugro B-45 and B-59 (2018) have St. Emanuel stations.
    sta = {"RW-072": (1110714.85, 201.82), "RW-071": (1110714.85 - 211.70, 201.82 - 13.86), "RW-070": (1110714.85 - 353.99, 201.82 - 0.12),
           "B-59": (1112140.50, 74.88), "B-45": (1112376.96, 45.22)}
    fugro = {h: "Fugro log reprinted without a text layer; read by eye (read_from_scans/0027-13-200_fugro_b45_b59.csv)" for h in ("B-59", "B-45")}
    fugro_fill = {"B-59": 2.5, "B-45": 0.0}
    for h, (s, o) in sta.items():
        x, y = place(s, o)
        d = holes.get(h)
        w = SE_WATER.get(h) or (water_from(d["remark"]) if d else (np.nan, ""))
        note = ("placed from its St. Emanuel station and offset" if h in ("RW-072", "B-59", "B-45") else
                "placed from its SH 288 station, taking that baseline as parallel to St. Emanuel (about 0.05 mi)")
        bor.append(dict(tag="TXDOT-3B", boring=h, crs=2278, x=round(x, 1), y=round(y, 1), ground_elev_ft=d["elev"] if d else SE_ELEV[h], depth_ft="",
                        fill_ft=d["fill"] if d else fugro_fill[h], fill_source="log text layer" if d else fugro[h], water_ft=w[0], water_note=w[1],
                        loc_note=note + f" (baseline fit to {len(surv)} surveyed borings, worst residual {res:.1f} ft)"))
    for h, d in holes.items():
        smp += d["rows"]
    return bor, smp


# ---------------------------------------------------------------- UPRR crossings (PSI 2024, Fugro 2020 logs)
def uprr(path, tag, pages):
    holes = read_wincore(path, tag)
    with pdfplumber.open(path, pages=pages) as pdf:
        t = "\n".join(p.extract_text() for p in pdf.pages)
    with pdfplumber.open(path, pages=[15, 16, 17]) as pdf:
        t3 = "\n".join(p.extract_text() or "" for p in pdf.pages)
    water = {}
    for m in re.finditer(r"^\s*((?:A?N?B|A?TB)[‐-]\d+)\s+[\d.]+\s+(NA|[\d.]+)\s+(‐|-|NA|[\d.]+)\s*$", t3, flags=re.M):
        k = re.sub(r"-0*", "-", m.group(1).replace("‐", "-"))
        if re.fullmatch(r"[\d.]+", m.group(3)):
            water[k] = (float(m.group(3)), "15 min after drilling (report Table 3.13)")
        elif re.fullmatch(r"[\d.]+", m.group(2)):
            water[k] = (float(m.group(2)), "during drilling (report Table 3.13)")
        else:
            water[k] = (np.nan, "not read (report Table 3.13)")
    bor = []
    for m in re.finditer(r"((?:A?N?B|A?TB)[‐-]\d+)\s+([\d.]+(?: \d)?)\s+([‐-]?[\d.]+)\s+([‐-]?[\d.]+)\s+([\d.]+)", t):
        h = m.group(1).replace("‐", "-")
        a, b_ = float(m.group(3).replace("‐", "-")), float(m.group(4).replace("‐", "-"))
        lon, lat = (a, b_) if a < 0 else (b_, a)          # one table has its latitude and longitude headings swapped
        key = next((k for k in holes if re.sub(r"-0*", "-", k) == re.sub(r"-0*", "-", h)), None)
        d = holes.get(key)
        w = water.get(re.sub(r"-0*", "-", h), (np.nan, "not in the report's table"))
        if d and (lw := water_from(d["remark"]))[0] == lw[0] and not np.isnan(w[0]) and abs(lw[0] - w[0]) > 2 and lw[1] == "during drilling":
            w = (w[0], w[1] + f"; the log's remark says {lw[0]:g} ft during drilling")
            FAULTS.append(f"{path.name.split('-draft')[0]}: the report table gives {w[0]:g} ft ({w[0] * 0.3048:.1f} m) for the water in {key} "
                          f"where its log says {lw[0]:g} ft ({lw[0] * 0.3048:.1f} m) during drilling; the table is used")
        bor.append(dict(tag=tag, boring=key or h, crs=4326, x=lon, y=lat, ground_elev_ft=float(m.group(5)), depth_ft=m.group(2).replace(" ", ""),
                        fill_ft=d["fill"] if d else "", fill_source="log text layer" if d else "", water_ft=w[0], water_note=w[1],
                        loc_note="report table (handheld GPS; elevation from Google Earth for the 2022 borings)"))
    smp = [r for d in holes.values() for r in d["rows"]]
    return bor, smp


# ---------------------------------------------------------------- I-45 Segment 3 (HVJ 2018)
def norm3(b):
    m = re.match(r"B-0*(\d+)([ABC])?", b)
    if not m:
        return b
    return f"B-{int(m.group(1))}{m.group(2) if m.group(1) == '158' and m.group(2) else ''}"


def ocr_words(path, pno, header=False):
    """Words and their positions (PDF points) from tesseract on a 200 dpi image; header=True reads only the top strip."""
    import json, os
    cache = pathlib.Path(os.environ.get("OCR_CACHE", tempfile.gettempdir())) / f"osj_ocr_{path.stem}_{pno}_{int(header)}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    out = _ocr(path, pno, header)
    cache.write_text(json.dumps(out))
    return out


def _ocr(path, pno, header):
    crop = ["-x", "0", "-y", "0", "-W", "1700", "-H", "330"] if header else []
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "200", "-gray", *crop, "-f", str(pno), "-l", str(pno), "-png", str(path), f"{td}/p"], check=True)
        png = next(pathlib.Path(td).glob("p*.png"))
        tsv = subprocess.run(["tesseract", str(png), "-", "--psm", "6", "tsv"], capture_output=True, text=True).stdout
    out = []
    for line in tsv.splitlines()[1:]:
        f = line.split("\t")
        if len(f) == 12 and f[11].strip():
            s = 72 / 200
            out.append(dict(text=f[11], x0=int(f[6]) * s, x1=(int(f[6]) + int(f[8])) * s, top=int(f[7]) * s, bottom=(int(f[7]) + int(f[9])) * s))
    return out


def _log_page(page, pno, bor, first):
    """First page of a Segment 3 log: fill thickness from its text layer, or from OCR when the page is a scan."""
    txt = page.extract_text() or ""
    if "DRILLING LOG" in txt:
        r = wincore_page(page)
        if r and r["hole"]:
            h = norm3(r["hole"])
            if h not in first:
                first[h] = ("log text layer", fill_from(r["marks"], r["fills"], r["elev"], r["ctx"]))
            elif r["fills"] and first[h][1] == 0:
                first[h] = ("log text layer", np.nan)      # fill continues on a later page: not read
    elif len(txt.strip()) < 50:
        hw = " ".join(w["text"] for w in ocr_words(SEG3, pno, header=True))
        m = re.search(r"Hole\s+(B-?\s?[0O]*\d+[A-C]?)", hw.replace("B- ", "B-"))
        if not m:                       # the first page of a log is the first page that names its hole
            return
        h = norm3(m.group(1).replace(" ", "").replace("O", "0"))
        if h in first:
            return
        ws = ocr_words(SEG3, pno)
        ticks = [int(w["text"]) for w in ws if re.fullmatch(r"\d{1,3}", w["text"]) and 58 < w["x0"] < 88 and w["top"] > 140]
        if not ticks or min(ticks) > 10:   # a later page of a log whose first page was not read
            return
        el = bor.get(h, {}).get("ground_elev_ft")
        xs = [w for w in ws if w["text"].startswith("Elev")]
        xe = min((w["x0"] for w in xs if w["top"] > 100), default=55)
        marks = sorted((mid(w), float(w["text"])) for w in ws if re.fullmatch(r"-?\d+\.\d", w["text"]) and xe - 22 < w["x0"] < xe + 25 and w["top"] > 140)
        fw = [w for w in ws if re.search(r"(?i)fill", w["text"]) and 150 < w["x0"] < 300 and 140 < w["top"] < 700]
        first[h] = ("OCR of the scanned log", fill_from(marks, [mid(w) for w in fw], el, fill_context(ws, fw, 150, 315)))


def split(path, first, last, td):
    """Pages first..last of a large PDF as a small temporary PDF (pdfplumber holds a whole large file in memory)."""
    out = pathlib.Path(td) / f"p{first}_{last}.pdf"
    subprocess.run(["qpdf", str(path), "--pages", ".", f"{first}-{last}", "--", str(out)], check=True)
    return out


def seg3():
    with tempfile.TemporaryDirectory() as td:
        return _seg3(td)


def _seg3(td):
    bor, smp = {}, []
    part = split(SEG3, 12, 22, td)
    with pdfplumber.open(part) as pdf:
        tab = "\n".join(pdf.pages[i].extract_text(layout=True) or "" for i in range(11))
        for m in re.finditer(r"(B-\d+\w*)[*#]*\s+(?:I-\d+(?: NB)?\s+)?(138\d{5})\s+(31\d{5})\s+(\S+)\s+(-?[\d.]+)\s+([\d.]+)\s+(\d+)", tab):
            h = norm3(m.group(1))
            bor[h] = dict(tag="TXDOT-SEG3", boring=h, crs=2278, x=float(m.group(3)), y=float(m.group(2)), ground_elev_ft=float(m.group(6)),
                          depth_ft=int(m.group(7)), fill_ft="", fill_source="", water_ft=np.nan, water_note="not read", loc_note="Table 2-1")
        last = None
        for line in tab.splitlines():
            if (m := re.match(r"\s*(B-\d+\w*)\s*$", line)):
                last = m.group(1); continue
            m = re.match(r"\s*(B-\d+\w*)?\s+(?:I-\d+|I-69 NB)\s*\w*\s+(\d+\+[\d.]+)\s+([\d.]+)\s+(NA|Dry|[\d.]+)\s+(--|NA|Dry|[\d.]+)\s+(--|NA|Dry|[\d.]+)", line)
            if m:
                h = norm3(m.group(1) or last or ""); last = None
                vals = [m.group(i) for i in (4, 5, 6)]
                if h in bor:
                    num = [float(v) for v in vals if re.fullmatch(r"[\d.]+", v)]
                    if re.fullmatch(r"[\d.]+", vals[2]):
                        bor[h].update(water_ft=float(vals[2]), water_note="10 min after drilling")
                    elif num:
                        bor[h].update(water_ft=num[-1], water_note="during drilling" if len(num) == 1 else "5 min after drilling")
                    elif vals[0] == "Dry":
                        bor[h].update(water_note=f"dry to {bor[h]['depth_ft']} ft")
                    else:
                        bor[h].update(water_note="wet rotary; not read")
            m = re.match(r"\s*(B-\d+)\s*\(PZ-\d+\)\s+(?:I-\d+\s*)?(?:NB\s*)?(\d+\+[\d.]+)\s+([\d.]+)\s+(Dry|[\d.]+)\s+([\d.]+)\s+([\d.]+)", line)
            if m and norm3(m.group(1)) in bor:
                bor[norm3(m.group(1))].update(water_ft=float(m.group(5)), water_note="piezometer, 30 days after installation")
    cols = [("depth_ft", 115, 160), ("p200", 160, 215), ("LL", 215, 255), ("PI", 255, 300), ("MC", 300, 345), ("wet_den", 345, 395),
                ("dry_den", 395, 445), ("lat_press", 445, 500), ("deviator", 500, 560)]
    cur = None
    with pdfplumber.open(split(SEG3, 342, 396, td)) as pdf:
        for page in pdf.pages:
            ws = page.extract_words()
            page.flush_cache()
            lines = {}
            for w in ws:
                if w["top"] > 150 and w["top"] < 740:
                    lines.setdefault(round(w["top"] / 4), []).append(w)
            for key in sorted(lines):
                l = sorted(lines[key], key=lambda w: w["x0"])
                if l[0]["x0"] < 115 and re.match(r"B-\d+", l[0]["text"]):
                    cur = norm3(l[0]["text"])
                rec = {c: "" for c in S_COLS[4:12]}
                rec["depth_ft"] = ""
                for w in l:
                    c = next((c for c, a, z in cols if a <= (w["x0"] + w["x1"]) / 2 < z), None)
                    if c and NUM.fullmatch(w["text"]) and c != "dry_den":
                        rec[c] = w["text"]
                if rec["MC"] and float(rec["MC"]) > 100:
                    FAULTS.append(f"Segment 3 laboratory summary, {cur} at {rec['depth_ft']} ft ({float(rec['depth_ft']) * 0.3048:.1f} m): "
                                  f"a moisture of {rec['MC']} % is printed; dropped as a misprint")
                    rec["MC"] = ""
                if cur and rec["depth_ft"] and any(rec[c] for c in ("MC", "LL", "PI", "deviator")):
                    smp.append(dict(tag="TXDOT-SEG3", boring=cur, page=page.page_number + 341, source="laboratory summary text layer",
                                    **{c: rec.get(c, "") for c in S_COLS[3:12]}))
    # fill from the first page of each log, text layer or OCR
    first = {}
    for a in range(74, 328, 20):
        z = min(a + 19, 327)
        with pdfplumber.open(split(SEG3, a, z, td)) as pdf:
            for page in pdf.pages:
                _log_page(page, page.page_number + a - 1, bor, first)
                page.flush_cache()
    for h, (src, f) in first.items():
        if h in bor:
            bor[h].update(fill_ft=f, fill_source=src)
    for h in bor:
        if bor[h]["fill_source"] == "":
            bor[h]["fill_source"] = "log not found"
    # B-33A: Table 2-1 puts it about 2.5 mi from its ramp; the coordinates in its own log's remarks (read by eye) are used
    if "B-33" in bor:
        FAULTS.append(f"Segment 3 Table 2-1 gives B-33A at N {bor['B-33']['y']:.0f}, E {bor['B-33']['x']:.0f}, about 2.5 mi (4 km) from the ramp its "
                      "station puts it on; the coordinates in its own log (N 13844343, E 3126257) are used")
        bor["B-33"].update(x=3126257.0, y=13844343.0,
                           loc_note="coordinates from its log's remarks (Table 2-1 gives N 13832204, E 3119774, about 2.5 mi off)")
    return list(bor.values()), smp


# ---------------------------------------------------------------- check against the St. Emanuel summary plates
def summary_check(smp):
    """Plates A-33 to A-40 repeat the Aviles lab results in a font whose digits are shifted to U+03EC-U+03F5. Decode the
    rows, find each LL, PL, PI triple (LL - PL = PI) and count how many appear among the LL, PI pairs read from the logs."""
    txt = subprocess.run(["pdftotext", "-f", "71", "-l", "78", "-raw", str(SE), "-"], capture_output=True, text=True).stdout
    dec = lambda t: "".join(chr(ord(c) - 0x3EC + 48) if 0x3EC <= ord(c) <= 0x3F5 else ("." if c == "\u0358" else c) for c in t)
    order = ["ACP-53", "ACP-54", "AST-55", "AST-56", "AST-57", "AST-58", "AST-59", "AST-60", "AST-61", "AST-62", "AST-63", "AST-66", "AST-67"]
    logs = {}
    for r in smp:
        if r["tag"] == "TXDOT-3B" and r.get("LL") and r.get("PI"):
            logs.setdefault(r["boring"], set()).add((float(r["LL"]), float(r["PI"])))
    bi, n, ok = -1, 0, 0
    for line in txt.splitlines():
        d = dec(line)
        m = re.match(r"^\S*?\D(\d\d)\s+(\d+)\s+(\d+\.\d)\s+(\d+\.\d)\s", d) or re.match(r"^(?:\(\S+\)\s+)?(\d+)\s+(\d+\.\d)\s+(\d+\.\d)\s", d)
        if not m:
            continue
        g = m.groups()
        if int(g[-3]) == 1:
            bi += 1
        vals = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", d[m.end():])]
        for i in range(len(vals) - 2):
            ll, pl, pi = vals[i:i + 3]
            if 15 <= ll <= 110 and ll >= pl and abs(ll - pl - pi) < 0.01 and pi == int(pi):
                n += 1; ok += (ll, pi) in logs.get(order[bi], set()); break
    return [dict(check="St. Emanuel summary plates: LL and PI rows", value=n),
            dict(check="of them found among the LL and PI read from the logs", value=ok)]


def main():
    bor, smp = [], []
    for b, s in (st_emanuel(), uprr(UP2, "TXDOT-UPRR2", [9, 10]), uprr(UPWB, "TXDOT-UPRRWB", [9, 10])):
        bor += b; smp += s
    old_b = OUT / "nhhip_borings.csv"
    if SEG3.exists():
        b, s = seg3(); bor += b; smp += s
    elif old_b.exists():
        print(f"{SEG3.name} not found: keeping the Segment 3 rows already in the CSVs")
        with open(old_b) as f:
            bor += [r for r in csv.DictReader(f) if r["tag"] == "TXDOT-SEG3"]
        with open(OUT / "nhhip_samples.csv") as f:
            smp += [r for r in csv.DictReader(f) if r["tag"] == "TXDOT-SEG3"]
    with open(OUT / "nhhip_borings.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=B_COLS); w.writeheader(); w.writerows({c: r.get(c, "") for c in B_COLS} for r in bor)
    with open(OUT / "nhhip_samples.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=S_COLS); w.writeheader(); w.writerows({c: r.get(c, "") for c in S_COLS} for r in smp)
    chk = summary_check(smp) + [dict(check="fault", value=f) for f in FAULTS]
    with open(OUT / "nhhip_checks.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["check", "value"]); w.writeheader(); w.writerows(chk)
    print("; ".join(f"{c['check']}: {c['value']}" for c in chk))
    for t in sorted({r["tag"] for r in bor}):
        print(t, sum(r["tag"] == t for r in bor), "borings,", sum(r["tag"] == t for r in smp), "sample lines")


if __name__ == "__main__":
    sys.exit(main())
