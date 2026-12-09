# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Build the web site from the pages in the repo. Run from the repo root:  python tools/build_site.py [--out _site] [--check]

Every Markdown page (README, docs/, docs/tools/, docs/portfolio/, docs/design_sheets/, solidworks/, handoff/, the
contributing and licensing pages) becomes an HTML page at the same path, so links between pages keep working. Images a
page shows are copied beside it. Links to code, tables and CAD files go to the repository. Nothing is written into the
repo itself; the output folder is not committed. --check fails if a link between pages points at nothing.
"""
import re, sys, shutil, pathlib, html
import markdown
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from osj import designs as _dz

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / (sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "_site")
REPO = "https://github.com/ticohannan/open-screw-jack"
IMG = {".png", ".jpg", ".jpeg", ".svg", ".gif"}
PAGES = ([ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "LICENSING.md"]
         + sorted((ROOT / "docs").rglob("*.md")) + sorted((ROOT / "solidworks").rglob("*.md")) + sorted((ROOT / "handoff").rglob("*.md")))
PAGESET = {p.resolve() for p in PAGES}
NAV = [("Guide", "docs/guide.md"), ("How we got here", "docs/story.md"), ("Builds", "docs/portfolio/README.md"), ("Tools", "docs/tools/README.md"), ("Fabrication", "docs/fabrication.md"), ("What was checked", "docs/evidence.md"),
       ("Findings", "docs/findings.md"), ("Worked house", "docs/mcilhenny.md"), ("Supplies", "docs/supplies.md"), ("Cost", "docs/cost.md"),
       ("Methods", "docs/methods.md"), ("Sources", "docs/bibliography.md"), ("Explorer", "docs/explorer/index.html")]
CSS = """
:root{--ink:#1f2328;--muted:#59636e;--line:#d8dee4;--bg:#ffffff;--soft:#f6f8fa;--link:#0b5cad;--note:#fff8e6;--noteline:#d4a72c}
@media (prefers-color-scheme:dark){:root{--ink:#e6edf3;--muted:#9aa4af;--line:#30363d;--bg:#0d1117;--soft:#161b22;--link:#6cb6ff;--note:#2a2410;--noteline:#9e7c1f}
 img{background:#fff;border-radius:4px}}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
header{border-bottom:1px solid var(--line);background:var(--soft);position:sticky;top:0;z-index:5}
header .in{max-width:1180px;margin:0 auto;padding:.55rem 1rem;display:flex;flex-wrap:wrap;gap:.2rem 1rem;align-items:baseline}
header a{color:var(--ink);text-decoration:none;font-size:.92rem}header a:hover,header a.on{color:var(--link)}header a.home{font-weight:700;margin-right:.6rem}
main{max-width:1180px;margin:0 auto;padding:1.2rem 1rem 4rem}
h1{font-size:1.9rem;line-height:1.2;margin:.6rem 0 1rem}h2{font-size:1.4rem;margin:2.2rem 0 .7rem;padding-bottom:.25rem;border-bottom:1px solid var(--line)}
h3{font-size:1.13rem;margin:1.6rem 0 .5rem}p,li{max-width:58rem}a{color:var(--link)}
code{font:.88em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--soft);padding:.1em .3em;border-radius:4px}
pre{background:var(--soft);padding:.8rem 1rem;border-radius:6px;overflow:auto}pre code{background:none;padding:0}
.tw{overflow-x:auto;margin:1rem 0}table{border-collapse:collapse;font-size:.9rem}th,td{border:1px solid var(--line);padding:.35rem .6rem;vertical-align:top;text-align:left}
th{background:var(--soft)}img{max-width:100%;height:auto}
tr.st-recommended td:first-child{border-left:5px solid #1a7f37;font-weight:600}tr.st-recommended{background:rgba(26,127,55,.07)}
tr.st-published td:first-child{border-left:5px solid #b35900}tr.st-published{background:rgba(179,89,0,.07);color:var(--muted)}
tr.st-earlier td:first-child{border-left:5px solid #8c959f}tr.st-earlier{color:var(--muted)}
tr.st-reference td:first-child{border-left:5px solid #0b5cad}
.legend{font-size:.85rem;color:var(--muted);margin:-.4rem 0 1rem}.legend span{display:inline-block;border-left:5px solid;padding-left:.35rem;margin-right:1rem}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:.8rem;margin:1rem 0}.cards a{display:block;border:1px solid var(--line);border-radius:8px;padding:.7rem .9rem;text-decoration:none;color:var(--ink);background:var(--soft)}
.cards a b{display:block;color:var(--link);margin-bottom:.2rem}.cards a:hover{border-color:var(--link)}
blockquote{margin:1rem 0;padding:.7rem 1rem;background:var(--note);border-left:4px solid var(--noteline);border-radius:0 6px 6px 0}blockquote p{margin:0;max-width:none}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:.85rem;max-width:1180px;margin:0 auto;padding:1rem}
"""


def site_path(p: pathlib.Path) -> pathlib.Path:
    """Where a repo file lands in the site. README.md is its folder's index."""
    r = p.resolve().relative_to(ROOT)
    if r.suffix == ".md":
        return r.with_name("index.html") if r.name == "README.md" else r.with_suffix(".html")
    return r


def rel(frm: pathlib.Path, to: pathlib.Path) -> str:
    import os
    return pathlib.PurePosixPath(os.path.relpath(to, frm.parent)).as_posix()


missing, copied = [], set()


def fix_link(src: pathlib.Path, url: str, is_img: bool) -> str:
    if re.match(r"^(https?:|mailto:|#|data:)", url) or not url:
        return url
    path, _, frag = url.partition("#")
    tgt = (src.parent / path).resolve()
    here = site_path(src)
    frag = "#" + frag if frag else ""
    try:
        tgt.relative_to(ROOT)
    except ValueError:
        missing.append((src, url)); return url
    if tgt.is_dir():
        if (tgt / "README.md").resolve() in PAGESET:
            return rel(here, site_path(tgt / "README.md")) + frag
        if (tgt / "index.html").exists():
            copy(tgt / "index.html"); return rel(here, site_path(tgt / "index.html")) + frag
        return f"{REPO}/tree/main/{tgt.relative_to(ROOT).as_posix()}"
    if not tgt.exists():
        missing.append((src, url)); return url
    if tgt in PAGESET:
        return rel(here, site_path(tgt)) + frag
    if is_img or tgt.suffix.lower() in IMG or tgt.suffix in (".html", ".pdf"):
        copy(tgt); return rel(here, site_path(tgt)) + frag
    return f"{REPO}/blob/main/{tgt.relative_to(ROOT).as_posix()}{frag}"


def copy(f: pathlib.Path):
    if f in copied:
        return
    copied.add(f); d = OUT / site_path(f); d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, d)
    if f.suffix == ".html":                                            # a stand-alone page brings the images beside it
        for g in f.parent.rglob("*"):
            if g.is_file() and g.suffix.lower() in IMG | {".js", ".css", ".json"}:
                copy(g)


LEGEND = ('<p class="legend"><span style="border-color:#1a7f37">recommended build of this study</span><span style="border-color:#b35900">published plan as found: not recommended</span>'
          '<span style="border-color:#8c959f">earlier proposal, superseded</span><span style="border-color:#0b5cad">commercial reference</span></p>')


def mark_rows(m):
    """Tint the rows of a table whose first cell is a build key, by where the build stands (`designs.standing`)."""
    hit = [0]

    def row(r):
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r.group(0), flags=re.S)[:2]]
        st = next((x for x in (_dz.standing(c) for c in cells if c) if x), None)
        if not st:
            return r.group(0)
        hit[0] += 1
        return r.group(0).replace("<tr>", f'<tr class="st-{st[0]}" title="{st[1]}">', 1)
    t = re.sub(r"<tr>.*?</tr>", row, m.group(0), flags=re.S)
    return t + (LEGEND if hit[0] >= 2 else "")


def render(src: pathlib.Path):
    text = src.read_text()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = re.sub(r'(<(?:a|img)\b[^>]*?\b(href|src)=")([^"]*)(")',
                  lambda m: m.group(1) + html.escape(fix_link(src, html.unescape(m.group(3)), m.group(2) == "src"), quote=True) + m.group(4), body)
    body = re.sub(r"<table>.*?</table>", mark_rows, body, flags=re.S)
    body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    m = re.search(r"^# (.+)$", text, flags=re.M)
    title = re.sub(r"[`*]", "", m.group(1)) if m else src.stem
    here = site_path(src)
    nav = "".join(f'<a href="{rel(here, site_path(ROOT / t))}"{" class=on" if (ROOT / t).resolve() == src.resolve() else ""}>{n}</a>' for n, t in NAV)
    lic = "CC BY-NC 4.0 (this page is under solidworks/)" if here.parts[0] == "solidworks" else "BSD-3-Clause"
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)} - open-screw-jack</title><style>{CSS}</style></head><body>"
            f'<header><div class="in"><a class="home" href="{rel(here, pathlib.Path("index.html"))}">open-screw-jack</a>{nav}<a href="{REPO}">Repository</a></div></header>'
            f"<main>{body}</main>"
            f'<footer>Copyright Tico Hannan. {lic}; licenses: <a href="{rel(here, site_path(ROOT / "LICENSING.md"))}">LICENSING</a>. '
            f'Source of this page: <a href="{REPO}/blob/main/{src.relative_to(ROOT).as_posix()}">{src.relative_to(ROOT).as_posix()}</a>. '
            f"Calculations only; nothing here has been load-tested.</footer></body></html>")
    d = OUT / here; d.parent.mkdir(parents=True, exist_ok=True); d.write_text(page)


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
NAV = [(n, t) for n, t in NAV if (ROOT / t).exists()]
for _, t in NAV:
    if t.endswith(".html"):
        copy(ROOT / t)
for p in PAGES:
    render(p)
(OUT / ".nojekyll").write_text("")
size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
print(f"site: {len(PAGES)} pages, {len(copied)} files copied, {size:.1f} MB in {OUT.relative_to(ROOT)}/")
for s, u in missing:
    print(f"  missing: {s.relative_to(ROOT)} -> {u}")
if missing and "--check" in sys.argv:
    sys.exit(1)
