# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Copy SOLIDWORKS files for the osj designs from an sw-parts workspace into this folder.

    python tools/publish_solidworks.py <path to sw-parts>

For each design built there (results/osj_<key>_asm/) it copies the native parts and assembly,
the STEP files SOLIDWORKS exported and its screenshots into solidworks/parts/<KEY>/. For each study run
there (sim/osj_*/results.json) it copies the plots and a cleaned results.json into
solidworks/studies/<study>/: local file paths are cut to the file name, and run times and pass/fail
fields are left out. It writes a README.md per part and per study and solidworks/comparison/README.md,
which gives each result for the jack beside the result of the open tools, with the inputs.
Reports and build logs from the workspace are not copied. This script is BSD-3-Clause; the
files it copies are not (see solidworks/README.md and solidworks/LICENSE).
"""
import json, re, shutil, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
import osj  # noqa: E402,F401  (text files as UTF-8 on every platform)
HERE = REPO / "solidworks"
PARTS_GLOB = ("*.SLDASM", "*.SLDPRT", "*.step", "*_sw_*.png")
DROP = {"verdicts", "not_done", "saved_before", "saved_after"}
NAMES = {"osj_v1_pipe_cantilever": ("V1", "36 in of 2 in Sch 40 pipe, fixed at the base, 1,000 lbf at the free end")}

QTY = {"blf": ("elastic buckling load", "kip", lambda v: v),           # load factor on 1,000 lbf
       "disp_mm": ("deflection under the study load (1,000 lbf; 100 psi for V2)", "mm", lambda v: v),
       "limit_load_n": ("plastic limit load (deflection 3 times the elastic line)", "N", lambda v: v),
       "von_mises_mpa": ("largest von Mises stress per 1,000 lbf, 3 mm from the face's edges left out", "MPa", lambda v: v)}


def fmt(v):
    return f"{v:.4g}" if abs(v) < 1 else f"{v:.2f}" if abs(v) < 100 else f"{v:.1f}"


def clean(o):
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            if k in DROP or k.endswith("_s"):
                continue
            if k == "document" and isinstance(v, str):
                v = re.split(r"[\\/]", v)[-1]
            out[k] = clean(v)
        return out
    if isinstance(o, list):
        return [clean(v) for v in o]
    return o


def design_key(study):
    m = re.match(r"osj_([a-z0-9]+)_", study)
    return NAMES.get(study, (m.group(1).upper() if m else study, ""))[0]


def main(ws: Path):
    ws = ws.resolve()
    rows, done = [], []
    # parts
    for d in sorted((ws / "results").glob("osj_*_asm")):
        key = d.name[4:-4].upper()
        out = HERE / "parts" / key
        page = next((p_.stem for p_ in (REPO / "docs/portfolio").glob("*.md") if p_.stem.replace("-", "") == key), key)   # J1C -> J1-C
        out.mkdir(parents=True, exist_ok=True)
        files = sorted({f for g in PARTS_GLOB for f in d.glob(g)})
        for f in files:
            shutil.copy2(f, out / f.name)
        asm = json.loads((d / f"{d.name}.asm.json").read_text(encoding="utf-8")) if (d / f"{d.name}.asm.json").exists() else {}
        (out / "README.md").write_text(
            f"# {key}: SOLIDWORKS parts and assembly\n\n"
            f"Built in SOLIDWORKS Student Edition 2025 from the specs in "
            f"[`handoff/solidworks/sw-parts/specs/`](../../../handoff/solidworks/sw-parts/specs/) "
            f"({', '.join(sorted({c['part'] for c in asm.get('components', [])})) or d.name}). "
            f"The design and its analyses are in [`docs/portfolio/{page}.md`](../../../docs/portfolio/{page}.md); "
            f"the open CAD to build from is in [`cad/`](../../../cad/).\n\n"
            "| File | What |\n|---|---|\n"
            + "".join(f"| `{f.name}` | {'assembly' if f.suffix == '.SLDASM' else 'part' if f.suffix == '.SLDPRT' else 'STEP exported by SOLIDWORKS' if f.suffix == '.step' else 'screenshot'} |\n" for f in files),
            encoding="utf-8")
        done.append(f"parts/{key}")
    # studies
    for d in sorted((ws / "sim").glob("osj_*")):
        res_f = d / "results.json"
        if not res_f.exists():
            continue
        res = json.loads(res_f.read_text(encoding="utf-8"))
        st = json.loads((d / "study.json").read_text(encoding="utf-8"))
        extra = {}            # a study run on its own writes results_<study id>.json
        for sid in [x["id"] for x in st.get("studies", [])]:
            f = d / f"results_{sid}.json"
            if f.exists():
                r2 = json.loads(f.read_text(encoding="utf-8"))
                res.setdefault("verdicts", []).extend(v for v in r2.get("verdicts", []) if v["study"] == sid)
                res.setdefault("studies", {}).update({k: v for k, v in r2.get("studies", {}).items() if k == sid})
                extra[sid] = r2
        out = HERE / "studies" / d.name
        out.mkdir(parents=True, exist_ok=True)
        pngs = sorted(d.glob("*.png"))
        for f in pngs:
            shutil.copy2(f, out / f.name)
        (out / "results.json").write_text(json.dumps(clean(res), indent=1), encoding="utf-8")
        exp = {(e["study"], e["quantity"], e.get("at")): e for e in st.get("_benchmark", {}).get("expected", [])}
        lines = []
        for v in res.get("verdicts", []):
            q = QTY.get(v["quantity"], (v["quantity"], "", lambda x: x))
            e = exp.get((v["study"], v["quantity"], v.get("at")), {})
            ladder = res["studies"][v["study"]]["ladder"]
            mesh = ", ".join(f"{l['size_mm']:g} mm ({l['elements']:,} elements)" for l in ladder if l.get("elements"))
            ref_src = e.get("closed_form", "")
            ref_name = ("closed form" if ref_src.startswith(("P L^3", "Euler", "closed form")) else
                        "beam theory" if ref_src.startswith(("fea.cantilever_limit_load", "beam theory")) else "CalculiX")
            rows.append((design_key(d.name), d.name, q[0], q[1], e.get("value"), ref_name, v["value"]))
            lines.append(f"- {q[0]}: {fmt(v['value'])} {q[1]} (SOLIDWORKS Simulation, finest of these meshes: {mesh}); "
                         f"{e.get('value', 'n/a')} {q[1]} ({ref_name}).")
        brief = st.get("brief", {}).get("question", "")
        (out / "README.md").write_text(
            f"# {d.name}\n\n{brief}\n\n"
            f"Study definition: [`handoff/solidworks/sw-parts/sim/{d.name}/study.json`](../../../handoff/solidworks/sw-parts/sim/{d.name}/study.json). "
            "Material: linear elastic steel, E 29,000 ksi, Poisson's ratio 0.30. Second-order tetrahedra.\n\n"
            "Results for the jack:\n\n" + "\n".join(lines) + "\n\n"
            "Files: " + ", ".join(f"`{f.name}`" for f in pngs) + (", " if pngs else "") + "`results.json` (mesh sizes, element counts, every value read).\n",
            encoding="utf-8")
        done.append(f"studies/{d.name}")
    # comparison
    cmp_dir = HERE / "comparison"; cmp_dir.mkdir(exist_ok=True)
    L = ["# Results for each design, two analyses side by side", "",
         "Each row is one result for one design, from the open tools in this repo and from SOLIDWORKS Simulation "
         "run on a part built from the same spec. Inputs for each are in the study's README.", "",
         "| Design | Study | Result | Unit | Open tools | Source | SOLIDWORKS Simulation |", "|---|---|---|---|---|---|---|"]
    for key, study, q, u, ref, src, val in rows:
        L.append(f"| {key} | [{study}](../studies/{study}/README.md) | {q} | {u} | {ref if ref is not None else 'n/a'} | {src} | {fmt(val)} |")
    (cmp_dir / "README.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(done)); print(f"{len(rows)} results in comparison/README.md")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
