# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
# %% [markdown]
# # 13 - One browsable page: selector, design portfolio, house loads, cost and ranking, tall lifts, SolidWorks hand-off
# Run from the repo root after 06 and 12:  `python analysis/13_site.py`
# Adds views to `docs/explorer/index.html` (made by 06) from the Markdown reports, and copies the images it
# needs into `docs/explorer/img/`. Open `docs/explorer/index.html` in any browser.

# %%
import sys, pathlib, re, json, shutil
ROOT = pathlib.Path(__file__).resolve().parents[1] if "__file__" in globals() else pathlib.Path.cwd()
sys.path.insert(0, str(ROOT))
import markdown
from PIL import Image
from osj import designs as dz
OUT = ROOT / "docs/explorer"; IMG = OUT / "img"; IMG.mkdir(parents=True, exist_ok=True)
REPO = "https://github.com/ticohannan/open-screw-jack/blob/main/"
used = {}


def put_image(src: pathlib.Path):
    """Copy an image into the page's img folder (palette-reduced to keep the page light); return its relative URL."""
    src = src.resolve()
    if src in used:
        return used[src]
    name = src.name if src.parent.name != "img" or "portfolio" not in str(src) else "p_" + src.name
    if src.parent.name == "figs":
        name = "f_" + src.name
    dst = IMG / name
    im = Image.open(src).convert("RGB")
    if im.width > 1500:
        im = im.resize((1500, round(im.height * 1500 / im.width)), Image.LANCZOS)
    im.quantize(colors=160, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(dst, optimize=True)
    used[src] = f"img/{name}"
    return used[src]


def convert(md_path: pathlib.Path, drop_title=False):
    text = md_path.read_text()
    html = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    base = md_path.parent

    def img(m):
        p = (base / m.group(2)).resolve()
        if not p.exists():
            return ""
        im = Image.open(p)
        cls = ' class="wide' if im.width >= 1000 else ""
        return f'{m.group(1)}{put_image(p)}" width="{im.width}" height="{im.height}" loading="lazy{cls}'
    html = re.sub(r'(<img alt="[^"]*" src=")([^"]+)', img, html)

    def link(m):
        href = m.group(1)
        if href.startswith(("http", "#")):
            return m.group(0)
        p = (base / href).resolve()
        try:
            rel = p.relative_to(ROOT)
        except ValueError:
            return m.group(0)
        return f'<a href="{REPO}{rel.as_posix()}"'
    html = re.sub(r'<a href="([^"]+)"', link, html)
    html = re.sub(r'<p>(<img [^>]*class="wide"[^>]*>)</p>', r'<div class="scroll pan">\1</div>', html)
    html = html.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    if drop_title:
        html = re.sub(r"^<h1>.*?</h1>", "", html, count=1, flags=re.S)
    return html


keys = [j.key for j in dz.VARIANTS + dz.TALL_VARIANTS]
FIRST = ["C1A", "C1", "S1", "X1", "X2", "J1", "J1-C", "TC", "TS"]
order = FIRST + [k for k in keys if k not in FIRST]
titles = {j.key: j.title for j in dz.VARIANTS + dz.TALL_VARIANTS}
arts = "".join(f'<article class="doc" id="design-{k.lower()}" data-key="{k}" hidden>{convert(ROOT / "docs/portfolio" / f"{k}.md")}</article>' for k in order)
opts = "".join(f'<option value="{k}">{k}: {titles[k][:70]}</option>' for k in order)
views = f"""
<div class="view" id="view-designs" hidden>
  <section>
    <label for="dpick">Design portfolio: build sheet, drawings, analysis results and cost for one design
      <select id="dpick">{opts}</select></label>
    <p class="lede">C1 and S1 are the cost and strength builds from the design search. X1 and X2 are the low-clearance jacks, J1 and J1-C the joist jacks, TC and TS the tall builds. The rest are the published designs and earlier proposals.</p>
  </section>
  <section>{arts}</section>
</div>
<div class="view" id="view-house" hidden><section><article class="doc">{convert(ROOT / "docs/mcilhenny.md")}</article></section></div>
<div class="view" id="view-cost" hidden>
  <section><article class="doc">{convert(ROOT / "docs/ranking.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "docs/cost.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "docs/optimization.md")}</article></section>
</div>
<div class="view" id="view-low" hidden>
  <section><article class="doc">{convert(ROOT / "docs/low_clearance.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "docs/site_kit.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "docs/coring_press.md")}</article></section>
</div>
<div class="view" id="view-supplies" hidden><section><article class="doc">{convert(ROOT / "docs/supplies.md")}</article></section></div>
<div class="view" id="view-tall" hidden><section><article class="doc">{convert(ROOT / "docs/tall_lifts.md")}</article></section></div>
<div class="view" id="view-solidworks" hidden>
  <section><article class="doc">{convert(ROOT / "handoff/solidworks/README.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "handoff/solidworks/HANDOVER.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "handoff/solidworks/KIT_GAPS.md")}</article></section>
  <section><article class="doc">{convert(ROOT / "handoff/solidworks/TEST_MATRIX.md")}</article></section>
</div>
"""
NAV = """
  <nav aria-label="Sections" class="tabs">
    <a href="#selector" data-view="selector">Selector</a>
    <a href="#designs" data-view="designs">Designs</a>
    <a href="#house" data-view="house">McIlhenny house</a>
    <a href="#cost" data-view="cost">Cost and ranking</a>
    <a href="#low" data-view="low">Low gaps and joists</a>
    <a href="#tall" data-view="tall">Tall lifts</a>
    <a href="#supplies" data-view="supplies">Supplies</a>
    <a href="#solidworks" data-view="solidworks">SolidWorks</a>
  </nav>
"""
CSS = """
.tabs { display: flex; gap: 6px; overflow-x: auto; padding: 2px 0 6px; position: sticky; top: 0; background: var(--bg); z-index: 5; }
.tabs a { flex: 0 0 auto; text-decoration: none; color: var(--ink); background: var(--surface); border: 1px solid var(--line); border-radius: 4px; padding: 8px 12px; font-weight: 500; font-size: 14px; }
.tabs a[aria-current="page"] { background: var(--ink); color: var(--surface); border-color: var(--ink); }
.tabs a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.view { display: grid; grid-template-columns: minmax(0, 1fr); gap: 14px; min-width: 0; }
.view[hidden] { display: none; }
.doc { min-width: 0; display: grid; grid-template-columns: minmax(0, 1fr); gap: 10px; }
.doc[hidden] { display: none; }
.doc h1 { font-size: 28px; } .doc h2 { margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--line); } .doc h3 { font-family: var(--display); font-size: 18px; font-weight: 600; margin: 6px 0 0; }
.doc p, .doc ul, .doc ol { margin: 0; max-width: 72ch; } .doc ul, .doc ol { padding-left: 20px; display: grid; gap: 4px; }
.doc table { width: auto; min-width: 60%; } .doc th, .doc td { white-space: normal; text-align: left; vertical-align: top; min-width: 64px; }
.doc td:first-child, .doc th:first-child { min-width: 90px; }
.doc code { font-size: 12.5px; background: var(--bg); padding: 1px 4px; border-radius: 3px; overflow-wrap: anywhere; }
.doc pre { background: var(--bg); padding: 10px; border-radius: 4px; overflow-x: auto; margin: 0; } .doc pre code { background: none; padding: 0; }
.doc img { width: 100%; height: auto; }
.doc .pan img { min-width: 860px; }
.doc .pan::after { content: "drag sideways to see the whole drawing"; display: block; font-size: 12px; color: var(--ink2); position: sticky; left: 0; }
@media (min-width: 900px) { .doc .pan::after { content: none; } }
.doc table { min-width: 620px; }
"""
JS = """
<script>
(function () {
  const names = ["selector", "designs", "house", "cost", "low", "tall", "supplies", "solidworks"];
  const pick = document.getElementById("dpick");
  function showDesign(k) {
    document.querySelectorAll("#view-designs article.doc").forEach(a => { a.hidden = a.dataset.key !== k; });
    pick.value = k;
  }
  function route() {
    let h = (location.hash || "#selector").slice(1), view = h;
    if (h.indexOf("design-") === 0) {
      const a = document.getElementById(h);
      if (a) { view = "designs"; showDesign(a.dataset.key); }
    }
    if (names.indexOf(view) < 0) view = "selector";
    names.forEach(n => { document.getElementById("view-" + n).hidden = n !== view; });
    document.querySelectorAll(".tabs a").forEach(a => { if (a.dataset.view === view) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    if (view === "selector") window.dispatchEvent(new Event("resize"));
  }
  pick.addEventListener("input", () => { showDesign(pick.value); try { history.replaceState(null, "", "#design-" + pick.value.toLowerCase()); } catch (e) { location.hash = "design-" + pick.value.toLowerCase(); } });
  showDesign("C1");
  addEventListener("hashchange", route);
  const v = document.getElementById("variant");
  if (v && [...v.options].some(o => o.value === "C1")) { v.value = "C1"; v.dispatchEvent(new Event("input")); }
  route();
})();
</script>
"""
page = (OUT / "index.html").read_text()
assert "view-selector" not in page, "run 06_explorer.py first: this page already has the extra views"
a = page.index('<section aria-label="Inputs">'); b = page.index("<footer>")
page = (page[:a] + NAV + '<div class="view" id="view-selector">\n  ' + page[a:b] + "</div>\n" + views + "\n  " + page[b:])
page = page.replace("</style>", CSS + "</style>", 1)
page = page.replace("</body>", JS + "</body>", 1)
page = page.replace('<p class="lede">Shop-built screw jacks for pier-and-beam house leveling: pick a design, the load on it and how far out of plumb it is.</p>',
                    '<p class="lede">Shop-built screw jacks for pier-and-beam house leveling. Pick a design, the load on it and how far out of plumb it is; '
                    'or open a design\'s build sheet, the McIlhenny house loads, the cost and ranking, the low-gap and joist jacks, the tall-lift tables, the supplies list, or the SolidWorks hand-off.</p>')
(OUT / "index.html").write_text(page)
files = sorted(p.name for p in IMG.iterdir())
keep = {pathlib.Path(v).name for v in used.values()} | {f"{k}.png" for k in keys}
for f in files:
    if f not in keep:
        (IMG / f).unlink()
tot = sum(p.stat().st_size for p in IMG.iterdir())
print(f"index.html {len(page) / 1024:.0f} KB; {len(list(IMG.iterdir()))} images, {tot / 1e6:.1f} MB")
