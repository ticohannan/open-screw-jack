# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Write the request files that go with the specs, in the sw-parts request format
(sw-parts/requests/_TEMPLATE.md and _FROM_OTHER_PROJECTS.md).  Run after check_with_kit.py:

    python handoff/solidworks/make_requests.py
"""
import json, pathlib, datetime
HERE = pathlib.Path(__file__).resolve().parent
WS = HERE / "sw-parts"
chk = json.loads((HERE / "kit_check.json").read_text())
man = json.loads((HERE / "manifest.json").read_text())
des = json.loads((HERE / "designs.json").read_text())["designs"]
DATE = "2026-11-25"
FIRST = "2026-11-24"
TOOLS_DATE = "2026-12-17"
RATED_DATE = "2026-12-21"            # the carriage studies held as rated (`..._carriage_static`)
NEW = {"X1", "X2", "J1", "J1-C"}        # designs added on DATE
SRC = "ticohannan/open-screw-jack:handoff/solidworks/sw-parts"
REL = {"units": {"part": "IPS", "drawing": [{"system": "IPS", "decimals": 3}], "primary": "IPS"}, "after_build": {"leave_open": "none"}}
WHAT = {"body": "welded body: base plate, pipe, cap plate and (where fitted) guide sleeve, modelled as one solid because it is one weldment. A 0.5 mm raised ring under the nut gives analyses a seat face.",
        "nut": "jacking nut, a stand-in hex with a plain bore 0.2 mm over the screw (threads are not modelled).",
        "screw": "screw with what is welded to it: stop collar at the bottom, head plate on top.",
        "foot": "base plate with the screw welded to it.", "socket": "socket plate with a flat-bar box welded on top; the post stands in it.",
        "post": "Southern Pine 4x4 post with a bore in its lower end for the screw.", "cap": "flat-bar box under a 4 x 8 cap plate with two lag holes.",
        "outer": "base plate and outer pipe with one cross hole for the pin.", "inner": "inner pipe with cross holes, cap plate, guide sleeve and nut seat.",
        "base": "base plate with the jacking nut welded through it and hanging below, one solid. Origin at the bottom of the nut.",
        "head": "loose head plate with a centre hole for the screw end; it is not welded to anything.",
        "fused": "analysis-only geometry: the whole jack as one bonded solid, screw at its root diameter, as in the CalculiX model."}


DENS = {"ASTM A36 Steel": 7850, "Plain Carbon Steel": 7800, "AISI 1020": 7900, "1020": 7900, "Pine": 560}  # kg/m3, SolidWorks library values


def mass_req(parts, chk, d, pine):
    """Mass check on the modelled solids (spec volume x library density), not the cut-list weight,
    which also counts lag screws and uses a catalog nut weight."""
    tot, terms = 0.0, []
    for pn in parts:
        sp = json.loads((WS / "specs" / f"{pn}.json").read_text())
        mat = sp.get("release", {}).get("material", "")
        rho = DENS.get(mat) or next((v for kk, v in DENS.items() if kk in mat), 7850)
        m = chk["parts"][pn]["volume_mm3"] * 1e-9 * rho; tot += m
        terms.append(f"{pn} {m:.3f} kg ({mat or 'steel'}, {rho} kg/m³)")
    return (f"Assembly mass within 1 % of **{tot:.3f} kg** ({tot / 0.45359:.2f} lb): the modelled volumes times the SolidWorks library densities, "
            + "; ".join(terms) + f". The open-screw-jack cut-list weight ({d['weight_lb']:.1f} lb) is higher and is not the target: "
            "it adds hardware that is not modelled (lag screws) and uses catalog nut weights. Weld metal is not modelled either; the built jack is about 1-2 % heavier than the model.")

def params_table(spec):
    rows = ["| Param | mm | in |", "|---|---|---|"]
    for k, v in spec["params"].items():
        if isinstance(v, (int, float)):
            rows.append(f"| `{k}` | {v:g} | {v / 25.4:.4g} |")
    return "\n".join(rows)


for a in man["assemblies"]:
    name, k = a["assembly"], a["design"]
    d = des[k]; P = d["parameters"]
    asm = json.loads((WS / "specs" / f"{name}.asm.json").read_text())
    L = [f"Status: open", f"Part: {name}", f"Requested: {DATE} by ticohannan", f"Source: {SRC}/requests/{name}.md", "",
         f"# open-screw-jack {k}: {P['title']}", "",
         "## Purpose",
         f"Native SolidWorks parts and assembly of shop-built screw jack design {k} from `ticohannan/open-screw-jack`, so the open-source analyses there "
         "can be repeated in SOLIDWORKS Simulation and so cut and weld drawings can come from SolidWorks. For review and analysis; nothing here is made from these files directly "
         "(the shop works from `docs/portfolio/" + k + ".md` in that repo).", "",
         f"Parts: {', '.join('`' + p + '`' for p in a['parts'])}. Build every part, then the assembly `{name}`.", "",
         "## Measured",
         "No bought part was measured. Stock sizes are nominal values from the standards; measure the nut you buy before trusting clearances.",
         "| Item | Value (mm) | How (caliper / datasheet / drawing) | Date |", "|---|---|---|---|"]
    for pn in a["parts"]:
        sp = json.loads((WS / "specs" / f"{pn}.json").read_text())
        for q, lab in (("pipe_od", "pipe outside diameter"), ("pipe_id", "pipe inside diameter"), ("rod_d", "screw major diameter"), ("af", "nut across flats"), ("nut_h", "nut length"),
                       ("wr_af", "wrench nut across flats")):
            if q in sp["params"]:
                L.append(f"| {pn}: {lab} | {sp['params'][q]:g} | datasheet (ASME B36.10 pipe, ASME B1.1 / B1.5 threads, ASME B18.2.2 nuts; nominal) | {DATE} |")
    L += ["", "## Frame",
          "Origin on the jack's axis at the underside of the base plate (or of the part, for parts other than the base). +Z up the jack, +Y along the beam being lifted, +X across it. "
          "Every part and the assembly use `\"base_plane\": \"top\"`.", "",
          "## Must-have requirements", "Values in mm; the inch value is in each table. Build each spec as written; volumes are from the kit's offline preview."]
    for i, pn in enumerate(a["parts"]):
        sp = json.loads((WS / "specs" / f"{pn}.json").read_text()); c = chk["parts"][pn]
        role = pn.rsplit("_", 1)[1]
        L += ["", f"### {chr(65 + i)}. `{pn}`", f"{i + 1}. {(lambda s: s[0].upper() + s[1:])(WHAT.get(role, role))}", "",
              f"   Expected volume **{c['volume_mm3']:,.3f} mm³** (steps: " + ", ".join(f"{s} {v:,.3f}" for s, v in c["steps"].items()) + ").", "", params_table(sp)]
    n0 = len(a["parts"])
    L += ["", f"### Assembly `{name}`",
          f"{n0 + 1}. {len(asm['components'])} components placed on the common axis, each offset measured from the origin of the component it refers to, by the expressions in `specs/{name}.asm.json`; "
          f"{len(asm['configurations'])} configurations: " + ", ".join(f"`{c}`" for c in asm["configurations"]) + ".",
          f"{n0 + 2}. No interference in any configuration (kit offline check passed on {DATE}).",
          f"{n0 + 3}. " + mass_req(a["parts"], chk, d, k == "TC"),
          "", "## Nice-to-have",
          "- An exploded view per the `explode` block.", "- A STEP export per configuration.", "",
          "## Mating parts and clearances",
          ("The screw passes through the nut bore (0.2 mm over, stand-in) and its top end sits in the head plate hole (1/16 in over). The wrench nut on the screw rests on the fixed nut when collapsed. No screws in the model."
           if P.get("recess") else "The screw passes through the cap plate hole (1/16 in over the screw) and the nut bore (0.2 mm over, stand-in). No screws in the model."), "",
          "Fasteners (one row per screw; sizes from the workspace's `fab/hardware.json`):",
          "| Use | Size × length | Head | Into (nut / insert / tapped / through) | Grip (Σ parts + washer) | Engagement | On hand? |", "|---|---|---|---|---|---|---|",
          ("| Lag screws through the lugs into the joist (not modelled) | 1/4 in × 1-1/2 in | hex | Southern Pine joist | lug and shim | about 1 in of thread | no |" if P.get("lugs") else
           ("| None | - | - | - | - | - | - |" if not P.get("lag") else
            "| Lag screws through the plate holes (not modelled) | 3/8 in × 4 in | hex | Southern Pine pad and beam | plate thickness | 2-1/2 in of thread | no |")), "",
          "## Material and process",
          "Welded mild steel: ASTM A36 plate and flat bar, ASTM A53 Grade B Schedule 40 pipe, low-carbon threaded rod (AISI 1018 / 1020 class)." +
          (" Post: Southern Pine No.2, pressure treated." if k == "TC" else "") +
          " Stick welded (E7018) or self-shielded flux core (E71T-11). Fused solids in the model stand for welded joints.", "",
          "## Fabrication", "Model only. The shop drawings are in open-screw-jack `docs/portfolio/`.", "",
          "## Release", "```json", json.dumps(dict(REL, material="ASTM A36 Steel"), indent=1), "```", "",
          "## Features the kit can't build natively",
          "- Acme threads above 1 in are not in the kit's thread table (`partspec/data/threads/acme.json` stops at 1-5): the 1-1/4-5 and 1-1/2-4 Acme screws have no cosmetic thread. See `KIT_GAPS.md` G3.",
          "- Weld beads and weld symbols are not modelled; joints are fused solids.",
          "- Drawings of these prismatic parts (kit gap d01).", "",
          "## Parameters to keep editable",
          "Every param in the specs; in the assembly " + ("`LIFT` (screw travel)" if P.get("recess") else "`EXT` (screw travel)") + (" and `N` (which cross hole is pinned)" if k == "TS" else "") + ".", "",
          "## Open questions",
          "- `non-blocking` SolidWorks library names for the materials: `ASTM A36 Steel` and `AISI 1020` are proposed; the pipe is given A36 because the library has no A53. Say if another entry should be used." +
          ("\n- `non-blocking` No library entry for Southern Pine: `Pine` is proposed for mass only (about 35 lb/ft³ needed)." if k == "TC" else ""),
          "- `non-blocking` `after_build.leave_open` is set to `none`.", "",
          "## Revisions"] + ([f"- {DATE}: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`."] if k in NEW else
                             [f"- {FIRST}: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`.",
                              f"- {DATE}: regenerated, nothing built yet. Coupling nuts are 1-3/8 in across flats (sellers' listings); Acme root diameters are the maker's (0.999 and 1.196 in)."])
    (WS / "requests" / f"{name}.md").write_text("\n".join(L) + "\n")

TOOL_WHAT = {"carriage": "the welded carriage as one solid: sleeve with its two end collars, two arms, seat plate, apron, toe plate, and a 0.03 in footprint pad on the toe's lip (the load face). "
                         "The sleeve's bore is 0.004 in larger on the radius between its two 0.5 in end bands, so the bands are faces of their own (the supports of the analysis).",
             "base": "the base plate, the doubler and the mast pipe as one solid (one weldment)."}
for a in man.get("tools", []):
    name, k = a["assembly"], a["tool"]
    asm = json.loads((WS / "specs" / f"{name}.asm.json").read_text())
    L = ["Status: open", f"Part: {name}", f"Requested: {TOOLS_DATE} by ticohannan", f"Source: {SRC}/requests/{name}.md", "",
         f"# open-screw-jack tool {k}: toe-jack carriage", "",
         "## Purpose",
         f"Native SolidWorks parts and assembly of toe-jack carriage {k} from `ticohannan/open-screw-jack` (`docs/tools/toe_carriage.md`), so the carriage's open-source analysis "
         "can be repeated in SOLIDWORKS Simulation. For review and analysis; the shop works from the fabrication sheets in `docs/fab/`.", "",
         f"Parts: {', '.join('`' + q + '`' for q in a['parts'])}. Build every part, then the assembly `{name}`.", "",
         "## Measured", "No bought part was measured. Pipe sizes are nominal (ASME B36.10, Schedule 40).", "",
         "## Frame", "Origin on the bottle jack's ram axis, on the base plate's top face. +X toward the toe, +Z up; `\"base_plane\": \"top\"`.", "",
         "## Must-have requirements", "Values in mm; build each spec as written; volumes are from the kit's offline preview."]
    for i, pn in enumerate(a["parts"]):
        sp = json.loads((WS / "specs" / f"{pn}.json").read_text()); c = chk["parts"][pn]
        role = pn.rsplit("_", 1)[1]
        L += ["", f"### {chr(65 + i)}. `{pn}`", f"{i + 1}. {(lambda s: s[0].upper() + s[1:])(TOOL_WHAT.get(role, role))}", "",
              f"   Expected volume **{c['volume_mm3']:,.3f} mm³** (steps: " + ", ".join(f"{s} {v:,.3f}" for s, v in c["steps"].items()) + ").", "", params_table(sp)]
    n0 = len(a["parts"])
    L += ["", f"### Assembly `{name}`",
          f"{n0 + 1}. The carriage placed on the base by `LIFT` along Z: " + ", ".join(f"`{c}` LIFT = {v['LIFT']:g} mm" for c, v in asm["configurations"].items()) + " (jack down, ram at full stroke).",
          f"{n0 + 2}. No interference in either configuration (kit offline check on {TOOLS_DATE}).", "",
          "## Not in the model", "- The bottle jack (bought), the swing guides on their wings (parts `osj_" + k.lower() + "_guide_375` model one guide; they are not placed here), weld beads.", "",
          "## Material and process", "Welded mild steel: ASTM A36 plate and bar, ASTM A53 Grade B Schedule 40 pipe. Fused solids stand for welded joints.", "",
          "## Fabrication", "Model only. The shop works from open-screw-jack `docs/fab/` (cut list, weld sheet, build steps); nothing is made from these files.",
          "- Process and machine: not decided (saw, drill and stick or flux-core welding at 70 A, per the fabrication sheets).",
          "- Orientation: not applicable (model only).", "- Compensation: none.", "- Check dimensions: none.", "",
          "## Release", "```json", json.dumps(dict(REL, material="ASTM A36 Steel"), indent=1), "```", "",
          "## Open questions", "- `non-blocking` `after_build.leave_open` is set to `none`.", "",
          "## Revisions", f"- {TOOLS_DATE}: first version, generated by open-screw-jack `handoff/solidworks/make_requests.py`."]
    (WS / "requests" / f"{name}.md").write_text("\n".join(L) + "\n")

for sname in man["studies"]:
    st = json.loads((WS / "sim" / sname / "study.json").read_text())
    exp = st["_benchmark"]["expected"]
    part = pathlib.Path(st["part"]["spec"]).stem
    L = ["Status: open", "Kind: analysis", f"Study: {sname}", f"Part: sw-parts:{part} rev 1", f"Requested: {(RATED_DATE if sname.endswith('_carriage_static') else TOOLS_DATE if 'carriage' in sname else DATE)} by ticohannan", f"Source: {SRC}/requests/{sname}.md", "",
         f"# {sname}", "", "## Why this analysis (the brief)", "Purpose: explore",
         st["brief"]["question"] + " It is a second, independent analysis of the same case.", "",
         "## Load cases"]
    for cn, c in st["load_cases"].items():
        L.append(f"- `{cn}`: " + "; ".join(f["note"] for f in c["fixtures"]) + ". " + "; ".join(f"{l['note']} ({l['n']:g} N)" for l in c["loads"]) + ". Source: open-screw-jack `analysis/03_solid_fea.py`.")
    L += ["", "## Material", f"Custom, linear isotropic: E {st['material']['custom']['e_mpa']:,} MPa, Poisson 0.30, density 7,850 kg/m³, yield {st['material']['custom']['yield_mpa']} MPa. "
          f"Source: {st['material']['custom']['source']}.", "",
          "## Acceptance (check / size)", "None: this is a reproduction, not a design check. Compare with:", ""]
    L += ["| Study | Quantity | Expected | Tolerance | Where the number comes from |", "|---|---|---|---|---|"]
    for e in exp:
        L.append(f"| {e['study']} | {e['quantity']}{' at ' + e['at'] if 'at' in e else ''}{' mode ' + str(e['mode']) if 'mode' in e else ''} | {e['value']} | {e['tol_pct']} % | {e['closed_form']} |")
    L += ["", "## Report", "Units IPS as well as SI. Plots: displaced shape; first buckling mode where there is one.", "",
          "## Open questions", ("- `non-blocking` This study holds faces in some directions only (`displacement` supports). It needs a runner that applies them (sw-claude-kit `docs/plans/simulation_supports.md`); "
                                "run with fixed supports it returns the numbers of the `_fixed` study, about 4 % less movement at the toe's end, and that is not a result for this study." if sname.endswith("_carriage_static") else
                                "- `non-blocking` The runner applies fixed supports only (sw-claude-kit KNOWN_ISSUES 2026-12-17): this study uses `fixed` and the CalculiX numbers are for the same fixed model." if "carriage" in sname else "- `non-blocking` The kit's simulation runner is not wired in yet (kit plan `docs/plans/simulation.md`, phases P1 and P2). Until it is, run the study from the script-level probe and report the same quantities."), "",
          "## Revisions", f"- {RATED_DATE}: first version." if sname.endswith("_carriage_static") else f"- {TOOLS_DATE}: first version." if "carriage" in sname else f"- {DATE}: first version." if any(x in sname for x in ("osj_x1", "osj_x2")) else f"- {FIRST}: first version.\n- {DATE}: regenerated; expected values recomputed."]
    (WS / "requests" / f"{sname}.md").write_text("\n".join(L) + "\n")
print("requests:", len(list((WS / "requests").glob("*.md"))))
