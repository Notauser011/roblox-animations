#!/usr/bin/env python3
import json
import sys

# Required shot keys (per schema: id, frames, set, look, actors)
REQUIRED_SHOT_KEYS = {"id", "frames", "set", "look", "actors"}

# Optional shot keys (all others are optional per schema)
OPTIONAL_SHOT_KEYS = {"setParams", "props", "camera", "framing", "shadow", "vfx", "crowds", "lookOverrides", "motionBlur", "startAt"}

# All valid shot keys
ALL_SHOT_KEYS = REQUIRED_SHOT_KEYS | OPTIONAL_SHOT_KEYS

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_final.py <project_name>")
        sys.exit(1)
    
    project = sys.argv[1]
    final_path = f"projects/{project}/final.json"
    
    try:
        with open(final_path) as f:
            d = json.load(f)
    except FileNotFoundError:
        print(f"Error: {final_path} not found")
        sys.exit(1)
    
    shots_obj = d["shots"]
    print("Top-level keys:", list(shots_obj.keys()))
    print("fps:", shots_obj["fps"], "width:", shots_obj["width"], "height:", shots_obj["height"], "shots count:", len(shots_obj["shots"]))
    
    issues = []
    for i, shot in enumerate(shots_obj["shots"]):
        shot_keys = set(shot.keys())
        
        # Check for required keys missing
        missing = REQUIRED_SHOT_KEYS - shot_keys
        if missing:
            issues.append(f"Shot {shot.get('id', i)}: MISSING required keys: {missing}")
        
        # Check for extra keys (not in our valid list)
        extra = shot_keys - ALL_SHOT_KEYS
        if extra:
            extra_summary = list(extra)[:3]
            issues.append(f"Shot {shot.get('id', i)}: EXTRA keys: {extra_summary}")
        
        # Check look value (extend list as new looks are added to looks/index.ts)
        valid_looks = ["DAY_SUN", "DAY_MOON", "DAY_COOL", "NIGHT_SUN", "NIGHT_MOON", "NIGHT_EMBER", "INTERIOR", "INTERIOR_NEUTRAL", "SUNSET", "OVERCAST", "FOG", "RAIN", "SNOW", "PEACH_HIGHKEY", "DUSK_MAGENTA"]
        look = shot.get("look")
        if look and look not in valid_looks:
            issues.append(f"Shot {shot.get('id', i)}: look '{look}' not in expected list")
        
        # Check actors
        for j, actor in enumerate(shot.get("actors", [])):
            if "character" not in actor:
                issues.append(f"Shot {shot.get('id', i)} actor {j}: missing 'character'")
            if "pos" not in actor:
                issues.append(f"Shot {shot.get('id', i)} actor {j}: missing 'pos'")
            elif len(actor.get("pos", [])) != 2:
                issues.append(f"Shot {shot.get('id', i)} actor {j}: pos should be 2-element, got {len(actor.get('pos'))}")
        
        # Check props
        for j, prop in enumerate(shot.get("props", [])):
            if "prop" not in prop:
                issues.append(f"Shot {shot.get('id', i)} prop {j}: missing 'prop'")
            elif "at" not in prop or len(prop["at"]) != 2:
                issues.append(f"Shot {shot.get('id', i)} prop {j}: 'at' should be 2-element tuple")
        
        # Check setParams (optional, but validate if present)
        if "setParams" in shot and shot["setParams"] is not None:
            sp_keys = set(shot["setParams"].keys())
            if "bowls" in shot["setParams"]:
                pass  # known optional

    if issues:
        print("\n--- ISSUES FOUND ---")
        for iss in issues[:30]:
            print(iss)
        if len(issues) > 30:
            print(f"... and {len(issues) - 30} more issues")
        sys.exit(1)
    else:
        print("\nNo structural issues found!")

    # Check cast
    cast = shots_obj.get("cast")
    if cast:
        print(f"\nCast has {len(cast)} characters:")
        for name, defn in cast.items():
            print(f"  {name}: skin={defn.get('skin')}, hair_style={defn.get('hair',{}).get('style')}, hair_color={defn.get('hair',{}).get('color')}, outfit_torso_kind={defn.get('outfit',{}).get('torso',{}).get('kind')}")
    else:
        print("\nNo cast data in shots object")

    # Check fps type
    if shots_obj["fps"] != 30:
        print(f"\nWARNING: fps is {shots_obj['fps']}, expected 30")
    else:
        print("\nfps is correct (30)")

if __name__ == '__main__':
    main()