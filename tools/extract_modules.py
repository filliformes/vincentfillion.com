"""Pull the real Move-facing data out of each module's module.json (local repos next to this one).

    python tools/extract_modules.py

Writes tools/modules_data.json: for every module in content.MODULES, its name, type, the 8
parameters on the Move's encoders (root page of ui_hierarchy) with labels and ranges, and its
menu pages. The site build embeds this file, so GitHub Actions does not need the module repos.
"""
import base64
import glob
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import content as C  # noqa: E402

PROJECTS = ROOT.parent
FOLDER = {"loopex": "loopbox-move"}


def label_for(key, params):
    p = params.get(key)
    if p:
        return p.get("name") or p.get("label") or key
    return key.replace("_", " ").title()


# Modules without a module.json (Loopex is an Overtake module): its README's first knob page.
MANUAL = {
    "loopex": {"abbrev": "LOOPEX", "type": "overtake", "pages": ["Loop", "Texture", "Tone", "Playheads", "HeadMix"],
               "knobs": [{"key": k.lower().replace(" ", "_"), "label": k, "min": 0, "max": 1, "def": d, "type": "float"}
                         for k, d in [("Speed", .5), ("Filter", .5), ("Pan", .5), ("Volume", .8),
                                      ("Start", 0), ("End", 1), ("Reverse", 0), ("Send A", .3)]]},
}

out = {}
for name, cat, code, desc in C.MODULES:
    if name in MANUAL:
        out[name] = MANUAL[name]
        print(f"{name:13} manual   8 knobs (README)")
        continue
    folder = FOLDER.get(name, f"{name}-move")
    files = glob.glob(str(PROJECTS / folder / "module.json")) + glob.glob(str(PROJECTS / folder / "src" / "module.json"))
    entry = {"knobs": [], "pages": [], "abbrev": name[:4].upper(), "type": None}
    m = json.load(open(files[0], encoding="utf-8")) if files else None
    if m is None:                                   # not cloned locally: read it from the public repo
        for path in ("module.json", "src/module.json"):
            r = subprocess.run(["gh", "api", f"repos/filliformes/{name}-move/contents/{path}", "-q", ".content"],
                               capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                m = json.loads(base64.b64decode(r.stdout))
                files = [f"github:{name}-move/{path}"]
                break
    if m:
        caps = m.get("capabilities", {}) or {}
        ui = caps.get("ui_hierarchy") or m.get("ui_hierarchy") or {}
        params = {}
        for p in (caps.get("chain_params") or m.get("chain_params") or []):
            k = p.get("key") or p.get("id")
            if k:
                params[k] = p
        root = (ui.get("levels") or {}).get("root") or {}
        for k in (root.get("knobs") or [])[:8]:
            p = params.get(k, {})
            entry["knobs"].append({
                "key": k, "label": label_for(k, params),
                "min": p.get("min", 0), "max": p.get("max", 1), "def": p.get("default"),
                "type": p.get("type", "float"),
            })
        entry["pages"] = [x.get("label") if isinstance(x, dict) else str(x) for x in (root.get("params") or [])][:10]
        entry["abbrev"] = m.get("abbrev") or entry["abbrev"]
        entry["type"] = m.get("component_type") or caps.get("component_type")
        entry["version"] = m.get("version")
    out[name] = entry
    print(f"{name:13} {('found' if files else 'MISSING'):8} {len(entry['knobs'])} knobs, {len(entry['pages'])} pages")

(ROOT / "tools" / "modules_data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
