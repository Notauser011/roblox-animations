#!/usr/bin/env python3
import json
import sys

# Main character definition (the "cheese" hero) - must match blocky-studio/data/main-character.json
MAIN_CHARACTER = {
  "skin": "#f6efdd",
  "hair": { "style": "spikyTop", "color": "#f2a90e" },
  "outfit": {
    "torso": { "kind": "hoodie", "color": "#ffc21c", "dots": "#f08c00", "motif": "cheese", "strings": True },
    "sleeves": { "color": "#ffc21c", "dots": "#f08c00", "cuff": "#f2ede4" },
    "legs": { "color": "#1d1a17", "accent": "#f08c00", "print": "cheese", "shoes": "#e8b400" }
  }
}

HAIR_STYLES = ["sidePart", "bob", "long", "ponytail", "tufts", "bun", "curly", "spikyTop", "bald", "beanie", "rainHat"]
TORSO_KINDS = ["plain", "varsity", "stripes", "plaid", "coat", "hoodie"]

def is_hex(s):
    if not isinstance(s, str): return False
    if not s.startswith("#"): return False
    if len(s) != 7: return False
    return all(c in "0123456789abcdefABCDEF" for c in s[1:])

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_cast.py <project_name>")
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
    cast = shots_obj.get("cast", {})
    
    issues = []
    
    # Check that "cheese" character exists (Galaxy Enforcer SOP)
    if "cheese" not in cast:
        issues.append("cast missing 'cheese' protagonist character")
    else:
        # Verify cheese matches main-character definition
        cheese = cast["cheese"]
        if cheese != MAIN_CHARACTER:
            issues.append("cast['cheese'] does not match main-character.json definition")
    
    for name, defn in cast.items():
        # skin
        if not is_hex(defn.get("skin")):
            issues.append(f"cast.{name}: skin '{defn.get('skin')}' is not #rrggbb")
        # hair
        hair = defn.get("hair", {})
        if hair.get("style") not in HAIR_STYLES:
            issues.append(f"cast.{name}: hair.style '{hair.get('style')}' not in {HAIR_STYLES}")
        if not is_hex(hair.get("color")):
            issues.append(f"cast.{name}: hair.color '{hair.get('color')}' not hex")
        # outfit
        outfit = defn.get("outfit", {})
        torso = outfit.get("torso", {})
        kind = torso.get("kind")
        if kind not in TORSO_KINDS:
            issues.append(f"cast.{name}: torso.kind '{kind}' not in {TORSO_KINDS}")
        if not is_hex(torso.get("color")):
            issues.append(f"cast.{name}: torso.color '{torso.get('color')}' not hex")
        # kind-specific required fields
        if kind == "varsity":
            if not is_hex(torso.get("strip")): issues.append(f"cast.{name}: varsity needs 'strip' hex")
            if "trim" in torso and not is_hex(torso.get("trim")): issues.append(f"cast.{name}: varsity trim not hex")
        if kind == "stripes":
            if not is_hex(torso.get("color2")): issues.append(f"cast.{name}: stripes needs 'color2' hex")
        if kind == "plaid":
            if not is_hex(torso.get("color2")): issues.append(f"cast.{name}: plaid needs 'color2' hex")
        if kind == "coat":
            if not is_hex(torso.get("trim")): issues.append(f"cast.{name}: coat needs 'trim' hex")
        if kind == "hoodie":
            if "dots" in torso and not is_hex(torso.get("dots")): issues.append(f"cast.{name}: hoodie dots not hex")
            if "motif" in torso and torso.get("motif") not in ["cheese", "none"]: issues.append(f"cast.{name}: hoodie motif invalid")
        # sleeves
        sleeves = outfit.get("sleeves")
        if sleeves is not None:
            if not is_hex(sleeves.get("color")): issues.append(f"cast.{name}: sleeves.color not hex")
            if "cuff" in sleeves and not is_hex(sleeves.get("cuff")): issues.append(f"cast.{name}: sleeves.cuff not hex")
            if "dots" in sleeves and not is_hex(sleeves.get("dots")): issues.append(f"cast.{name}: sleeves.dots not hex")
            if "length" in sleeves and not (isinstance(sleeves.get("length"),(int,float)) and 0 <= sleeves.get("length") <= 1):
                issues.append(f"cast.{name}: sleeves.length not 0..1")
        # legs
        legs = outfit.get("legs", {})
        if not is_hex(legs.get("color")): issues.append(f"cast.{name}: legs.color not hex")
        if "shoes" in legs and not is_hex(legs.get("shoes")): issues.append(f"cast.{name}: legs.shoes not hex")
        if "accent" in legs and not is_hex(legs.get("accent")): issues.append(f"cast.{name}: legs.accent not hex")
        if "print" in legs and legs.get("print") not in ["cheese", "none"]: issues.append(f"cast.{name}: legs.print invalid")

    if issues:
        print("CAST ISSUES:")
        for i in issues:
            print(" ", i)
        sys.exit(1)
    else:
        num_chars = len(cast)
        print(f"CAST OK - {num_chars} characters valid, including cheese protagonist")

    # Check for extra keys in cast defs
    allowed_char_keys = {"skin", "hair", "outfit"}
    allowed_hair_keys = {"style", "color"}
    allowed_outfit_keys = {"torso", "sleeves", "legs"}
    extra_key_issues = []
    for name, defn in cast.items():
        extra = set(defn.keys()) - allowed_char_keys
        if extra: extra_key_issues.append(f"cast.{name}: extra keys {extra}")
        extra = set(defn.get("hair",{}).keys()) - allowed_hair_keys
        if extra: extra_key_issues.append(f"cast.{name}.hair: extra keys {extra}")
        extra = set(defn.get("outfit",{}).keys()) - allowed_outfit_keys
        if extra: extra_key_issues.append(f"cast.{name}.outfit: extra keys {extra}")
    
    if extra_key_issues:
        for issue in extra_key_issues:
            print(issue)
    else:
        print("Cast extra-key check passed")