# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
"""Check every generated spec with sw-claude-kit's own offline tools (no SolidWorks needed).

    git clone https://github.com/ticohannan/sw-claude-kit
    pip install build123d numpy pillow
    python handoff/solidworks/check_with_kit.py /path/to/sw-claude-kit

For each part: `python -m partspec preview` (per-step volumes, bounding box, preview image) -> drafts/<part>/.
For each assembly: `python -m partspec asm` (placement per configuration, interference).
For each study: `partspec.simspec.load` (schema and face selectors).
Writes handoff/solidworks/kit_check.json and prints one line per item."""
import sys, json, subprocess, shutil, pathlib, os
HERE = pathlib.Path(__file__).resolve().parent
WS = HERE / "sw-parts"
kit = pathlib.Path(sys.argv[1]).resolve()
py = sys.argv[2] if len(sys.argv) > 2 else sys.executable
res = {"kit_version": (kit / "VERSION").read_text().strip(), "parts": {}, "assemblies": {}, "studies": {}}
env = dict(os.environ, PYTHONPATH=str(kit))


def last_json(text):
    i = text.find("{")
    return json.loads(text[i:]) if i >= 0 else None


for sp in sorted((WS / "specs").glob("*.json")):
    if sp.name.endswith(".asm.json"):
        continue
    r = subprocess.run([py, "-m", "partspec", "preview", str(sp)], cwd=kit, capture_output=True, text=True, env=env)
    name = sp.stem
    try:
        out = last_json(r.stdout)
        m = out["metrics"] if "metrics" in out else out
        d = WS / "drafts" / name; d.mkdir(parents=True, exist_ok=True)
        (d / "metrics.json").write_text(json.dumps(m, indent=1) + "\n")
        if out.get("png") and pathlib.Path(out["png"]).exists():
            shutil.copy(out["png"], d / "preview.png")
        res["parts"][name] = dict(ok=bool(m.get("valid")), volume_mm3=m.get("volume_mm3"), bbox_mm=m.get("bbox_mm") or m.get("bbox"),
                                  steps={s["id"]: s["volume_mm3"] for s in m.get("steps", [])}, notes=out.get("notes", []))
        print("part", name, "ok" if m.get("valid") else "INVALID", m.get("volume_mm3"))
    except Exception as e:
        res["parts"][name] = dict(ok=False, error=(r.stdout + r.stderr)[-600:])
        print("part", name, "FAILED", (r.stdout + r.stderr)[-300:].replace("\n", " "))
for sp in sorted((WS / "specs").glob("*.asm.json")):
    name = sp.name[:-9]
    outd = WS / "drafts" / name; outd.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([py, "-m", "partspec", "asm", str(sp), "--ws", str(WS), "--out", str(outd)], cwd=kit, capture_output=True, text=True, env=env)
    txt = r.stdout + r.stderr
    try:
        out = last_json(r.stdout)
        res["assemblies"][name] = dict(ok=bool(out.get("ok")), summary={k: out[k] for k in out if k in ("ok", "problems", "interference", "volume_mm3", "configurations")})
        print("assembly", name, "ok" if out.get("ok") else "PROBLEMS", str(out.get("problems"))[:200])
    except Exception:
        res["assemblies"][name] = dict(ok=False, error=txt[-800:])
        print("assembly", name, "FAILED", txt[-400:].replace("\n", " "))
sys.path.insert(0, str(kit))
try:
    from partspec import simspec
    for st in sorted((WS / "sim").glob("*/study.json")):
        try:
            ss = simspec.load(str(st))
            res["studies"][st.parent.name] = dict(ok=True, studies=[s.id if hasattr(s, "id") else str(s) for s in ss.order()])
            print("study", st.parent.name, "ok")
        except Exception as e:
            res["studies"][st.parent.name] = dict(ok=False, error=str(e)[:500])
            print("study", st.parent.name, "FAILED", str(e)[:300])
except Exception as e:
    print("simspec not importable:", e)
(HERE / "kit_check.json").write_text(json.dumps(res, indent=1) + "\n")
