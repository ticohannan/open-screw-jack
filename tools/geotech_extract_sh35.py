# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Read the boring logs of the Spur 5 (SH 35) geotechnical report from its text layer.

Run from the repo root (about 3 min):  python tools/geotech_extract_sh35.py
Reads  data/geotech/txdot/G157-19_Final_R1_SH35_Geotechnical_Report.pdf
Writes data/geotech/sh35_borings.csv  (Table 1 survey data, fill thickness from section 4.1, water from the log remarks)
       data/geotech/sh35_samples.csv  (one row per sample line of the WinCore logs, Plates A-3 to A-58)

Sample depth is placed from the depth ticks of each log page (a straight-line fit of tick position to depth); it is good
to about 1 ft. Lateral pressure and deviator stress are the triaxial columns (psi); pp_tsf is the pocket penetrometer.
"""
import re, csv, pathlib, sys
import numpy as np
import pdfplumber

ROOT = pathlib.Path(__file__).resolve().parents[1]
PDF = ROOT / "data/geotech/txdot/G157-19_Final_R1_SH35_Geotechnical_Report.pdf"
OUT = ROOT / "data/geotech"


def norm(b):
    m = re.match(r"B-0*(\d+)", b or "")
    return f"B-{int(m.group(1))}" if m else b


def main():
    rows, text_pages, remarks = [], [], {}
    with pdfplumber.open(PDF) as pdf:
        for pno, page in enumerate(pdf.pages):
            if pno < 40:
                text_pages.append(page.extract_text() or "")
            words = page.extract_words()
            head = " ".join(w["text"] for w in words[:60])
            if "DRILLING" not in head or "WinCore" not in head:
                continue
            hole = next((norm(words[i + 1]["text"]) for i, w in enumerate(words[:-1]) if w["text"] == "Hole"), None)
            full = page.extract_text() or ""
            m = re.search(r"Remarks:(.*?)(?:Survey Coordinates|The ground water|Driller)", full, flags=re.S)
            if m and hole not in remarks:
                remarks[hole] = " ".join(m.group(1).split())
            ticks = [(float(w["text"]), (w["top"] + w["bottom"]) / 2) for w in words
                     if 28 < w["x0"] < 46 and re.fullmatch(r"\d{1,3}", w["text"]) and int(w["text"]) % 5 == 0 and w["top"] > 125]
            if len(ticks) < 3:
                continue
            d, y = np.array(ticks).T
            k, b = np.polyfit(y, d, 1)
            lines = {}
            for w in words:
                if w["x0"] > 285 and 128 < w["top"] < 700:
                    lines.setdefault(round(w["top"] / 3), []).append(w)
            for ws in lines.values():
                ws.sort(key=lambda w: w["x0"])
                rec = dict(boring=hole, page=pno + 1, lat_press="", deviator="", MC="", LL="", PI="", wet_den="", pp_tsf="", p200="")
                rec["depth_ft"] = round(k * np.mean([(w["top"] + w["bottom"]) / 2 for w in ws]) + b, 1)
                rest = []
                for w in ws:
                    x, t = w["x0"], w["text"]
                    num = re.fullmatch(r"[\d.]+", t)
                    if 288 <= x < 310 and num: rec["lat_press"] = t
                    elif 310 <= x < 345 and num: rec["deviator"] = t
                    elif 345 <= x < 372 and t.isdigit(): rec["MC"] = t
                    elif 372 <= x < 390 and t.isdigit(): rec["LL"] = t
                    elif 390 <= x < 406 and t.isdigit(): rec["PI"] = t
                    elif 406 <= x < 438 and num: rec["wet_den"] = t
                    else: rest.append(t)
                r = " ".join(rest)
                if (mm := re.search(r"P=([\d.]+)(\+?)", r)): rec["pp_tsf"] = mm.group(1) + mm.group(2)
                if (mm := re.search(r"-#200=(\d+)%", r)): rec["p200"] = mm.group(1)
                if any(rec[c] for c in ("MC", "LL", "PI", "deviator", "pp_tsf")):
                    rows.append(rec)

    t = "\n".join(text_pages)
    tab = re.findall(r"^\s*(B-\d+)\(?\d?\)?\s+(\d+)\s+(138\d{5}\.\d+)\s+(313\d{4}\.\d+)\s+~?(\d+\+[\d.]+)\S*\s+~?([\d.]+)\s+(LT|RT)\S*\s+([\d.]+)", t, flags=re.M)
    sec = t[t.index("Subsurface Conditions\nDetails"):t.index("Groundwater: Groundwater levels")] if "Subsurface Conditions\nDetails" in t else ""
    fill, cur = {}, None
    for line in sec.splitlines():
        m = re.match(r"\s*(B-\d+)(?: \(cont\.\))?\s+([\d.]+)\s*-\s*([\d.]+)\s+(.*)", line)
        if m:
            cur = m.group(1); fill.setdefault(cur, 0.0)
            if m.group(4).startswith("Fill"): fill[cur] = max(fill[cur], float(m.group(3)))
            continue
        m = re.match(r"\s*([\d.]+)\s*-\s*([\d.]+)\s+(.*)", line)
        if m and cur and m.group(3).startswith("Fill"): fill[cur] = max(fill[cur], float(m.group(2)))
    seen, bor = set(), []
    for b, depth, n, e, sta, off, side, elev in tab:
        if b in seen: continue
        seen.add(b)
        rem = remarks.get(b, "")
        dr = re.search(r"encountered at a depth of ([\d.]+)'", rem)
        st = re.search(r"measured at ([\d.]+)' after", rem)
        bor.append(dict(boring=b, depth_ft=depth, northing_ftUS=n, easting_ftUS=e, station=sta, offset=f"{off} {side}", ground_elev_ft=elev,
                        fill_ft=fill.get(b, ""), water_drilling_ft=dr.group(1) if dr else ("dry" if "not encountered" in rem else ""),
                        water_15min_ft=st.group(1) if st else "", remark=rem))
    with open(OUT / "sh35_borings.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(bor[0])); w.writeheader(); w.writerows(bor)
    cols = ["boring", "page", "depth_ft", "MC", "LL", "PI", "wet_den", "lat_press", "deviator", "pp_tsf", "p200"]
    with open(OUT / "sh35_samples.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows({c: r[c] for c in cols} for r in rows)
    print(f"{len(bor)} borings, {len(rows)} sample lines")


if __name__ == "__main__":
    sys.exit(main())
