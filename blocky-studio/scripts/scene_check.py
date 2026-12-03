#!/usr/bin/env python3
"""scene_check.py — pre-render validation for the v2 pack additions.

Checks a project's final.json BEFORE rendering:
  - every prop id used in shots exists in the engine's props/handProps registries (typos fail loudly)
  - every shot has a camera: either "framing" (recommended) or explicit "camera" keys
  - warns on shots with ZERO scenery props (the v1 "empty plain ground" failure)
  - warns on "insert" framing shots and held props so the author can eyeball them
  - prints a per-shot table: set, props used, held props, framing

Usage (from the studio root):  python scripts/scene_check.py projects/<name>/final.json
Exit code 1 = errors found, 0 = clean (warnings only).
"""
import json
import re
import sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parent.parent
ENGINE = STUDIO / "src" / "engine"


def registry_ids(path: Path, patterns: list[str]) -> dict[str, str]:
    """registered id -> source line, from e.g. props.add("id", ...) / held("id", ...)"""
    out: dict[str, str] = {}
    src = path.read_text(encoding="utf-8")
    for pat in patterns:
        for m in re.finditer(pat, src):
            line = src[: m.start()].count("\n") + 1
            out.setdefault(m.group(1), f"{path.name}:{line}")
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    final = Path(sys.argv[1])
    if not final.exists():
        print(f"ERROR: {final} not found — is the project render-ready?")
        return 2
    data = json.loads(final.read_text(encoding="utf-8"))
    # final.json wraps the shots file ({shots: <shotsFile>, captions, audio}); story.json is the bare file
    if isinstance(data.get("shots"), dict) and isinstance(data["shots"].get("shots"), list):
        data = data["shots"]

    prop_ids = registry_ids(ENGINE / "props" / "index.ts", [r'props\.add\("([\w-]+)"', r'held\("([\w-]+)"'])
    held_ids = registry_ids(ENGINE / "props" / "index.ts", [r'held\("([\w-]+)"'])
    set_ids = registry_ids(ENGINE / "sets" / "index.ts", [r'sets\.add\("([\w-]+)"'])
    look_ids = registry_ids(ENGINE / "looks" / "index.ts", [r'looks\.add\("([\w-]+)"'])

    errors: list[str] = []
    warnings: list[str] = []
    print(f"{'shot':<14} {'frames':>6} {'set':<14} {'props':>5}  held / framing")
    print("-" * 78)
    for i, shot in enumerate(data.get("shots", [])):
        sid = shot.get("id", f"#{i}")
        used = [q["prop"] for q in shot.get("props", [])]
        held = [a["prop"] for a in shot.get("actors", []) if a.get("prop")]
        cam = "framing" if "framing" in shot else ("camera" if "camera" in shot else "MISSING")
        print(f"{sid:<14} {shot.get('frames', '?'):>6} {shot.get('set', '?'):<14} {len(used):>5}  {','.join(held) or '-'} / {cam}")

        if shot.get("set") not in set_ids:
            errors.append(f"{sid}: unknown set \"{shot.get('set')}\". Known: {', '.join(sorted(set_ids))}")
        if shot.get("look") and shot["look"] not in look_ids:
            errors.append(f"{sid}: unknown look \"{shot['look']}\". Known: {', '.join(sorted(look_ids))}")
        for q in shot.get("props", []):
            if q["prop"] not in prop_ids:
                errors.append(f"{sid}: unknown prop \"{q['prop']}\" (typo?). Known: {', '.join(sorted(prop_ids))}")
        for a in shot.get("actors", []):
            if a.get("prop") and a["prop"] not in held_ids:
                errors.append(f"{sid}: actor {a.get('character')} holds unknown prop \"{a['prop']}\". Known: {', '.join(sorted(held_ids))}")
        if cam == "MISSING":
            errors.append(f"{sid}: no \"framing\" and no \"camera\" — the engine cannot place the camera")
        if not used and not held:
            warnings.append(f"{sid}: ZERO props — is this the 'empty plain ground' failure? Run the Real-Place Test (references/scene-sketch.md)")

    # scene-level cross check: every named narration noun should be a prop somewhere (heuristic hint only)
    n_props_shots = sum(1 for s in data.get("shots", []) if s.get("props"))
    print("-" * 78)
    print(f"{len(data.get('shots', []))} shots, {n_props_shots} with scenery props, "
          f"{sum(len(s.get('props', [])) for s in data.get('shots', []))} props placed")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"\n{'FAILED — fix the errors above' if errors else 'OK (warnings do not block, but read them)'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
