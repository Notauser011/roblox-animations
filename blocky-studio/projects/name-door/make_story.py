"""Builds projects/name-door/story.json — the shots, staged from scenes.md.

Run:  .venv/Scripts/python projects/name-door/make_story.py
Then: npx tsx scripts/build-video.ts projects/name-door
"""
import json, re, pathlib

D = pathlib.Path(__file__).parent
script = (D / "script.txt").read_text(encoding="utf-8").strip()
wdoc = json.loads((D / "words.json").read_text(encoding="utf-8"))
WORDS = wdoc["words"]
FPS = 30

# ---- sentence -> first word index -------------------------------------------
flat = re.sub(r"\s+", " ", script)
sents = [s.strip() for s in re.findall(r"[^.!?]+[.!?]+\"?|[^.!?]+$", flat) if s.strip()]
S, n = [], 0
for s in sents:
    S.append(n)
    n += len(s.split())
assert n == len(WORDS), f"sentence split {n} != words.json {len(WORDS)}"


def fr(i):
    return round(WORDS[i]["t"] * FPS)


# ---- the street the whole film happens on ------------------------------------
# street runs along -Z.  camera normally stands at +Z.  wall face at z = -5.55.
WALL = [-3.0, 3.0, -5.40]         # face of the town's list wall
WALL_LINE = [-5.15, 4.30, -5.42]  # a deep line, left hand column
WALL_BLANK = [-0.85, 3.65, -5.42] # the uncut line (blank index 3 of the small wall)
CAKE = [6.2, 3.75, -5.0]
SEAM = [0.0, 0.35, -4.2]
SLAB = [-1.5, 6.0, -4.2]
HANDLE = [-3.35, 4.60, -3.95]
BOWL = [1.0, 3.30, -2.9]
BELOW_WALL = [0.0, 6.0, -16.30]
BELOW_MARK = [1.72, 5.68, -16.28]
BELOW_NAMES = [-4.0, 5.20, -16.28]

STREET_PROPS = [
    {"prop": "nameWall", "at": [-3.0, -6.0], "width": 10, "height": 5, "rows": 6, "cols": 2, "blank": 3},
    {"prop": "well", "at": [4.8, -2.0], "radius": 1.7},
    {"prop": "marketStall", "at": [6.2, -5.0], "yaw": -15},
    {"prop": "shopFront", "at": [9.0, -12.0], "yaw": -70},
    {"prop": "streetLamp", "at": [-8.2, -1.0]},
    {"prop": "cart", "at": [-7.6, 1.6], "yaw": 150},
    {"prop": "crate", "at": [7.2, 3.6]},
    {"prop": "crate", "at": [8.0, 3.0], "scale": 0.8},
    {"prop": "sack", "at": [8.4, 1.4]},
    {"prop": "barrel", "at": [7.6, 2.4]},
]

BELOW_PROPS = [
    {"prop": "nameWall", "at": [0.0, -17.0], "width": 16, "height": 10, "rows": 8, "cols": 4, "mark": 14,
     "color": "#b9b3a6", "faceColor": "#cdc6b6", "carveColor": "#7d7568", "markColor": "#f6efdd"},
    {"prop": "bench", "at": [4.2, -12.0], "yaw": 20},
    {"prop": "streetLamp", "at": [-6.0, -8.0], "glow": 1},
    {"prop": "streetLamp", "at": [6.5, -11.0], "glow": 1},
    {"prop": "streetLamp", "at": [-6.5, -15.0], "glow": 1},
    {"prop": "well", "at": [-8.5, -12.5], "radius": 1.6},
]

NIGHT_PROPS = [
    {"prop": "rubble", "at": [-1.5, -2.6], "count": 16},
    {"prop": "rubble", "at": [-4.2, -2.2], "count": 10},
    {"prop": "rubble", "at": [2.6, -2.4], "count": 9},
    {"prop": "cart", "at": [-6.4, -5.2], "yaw": 200},
    {"prop": "streetLamp", "at": [-8.4, -1.4], "glow": 1},
    {"prop": "crate", "at": [6.4, 0.4]},
    {"prop": "sack", "at": [5.6, 1.6]},
]

STAIR_PROPS = [
    {"prop": "stairs", "at": [0.0, -5.6], "y": -0.15, "steps": 8, "width": 6.0, "rise": 0.8, "run": 1.4},
    {"prop": "rubble", "at": [2.8, -3.0], "count": 8},
    {"prop": "rubble", "at": [-3.0, -2.6], "count": 7},
    {"prop": "streetLamp", "at": [-4.0, -8.0], "glow": 1},
    {"prop": "streetLamp", "at": [4.0, -8.0], "glow": 1},
]

CAKE_VFX = {"type": "props", "items": [
    {"shape": "box", "pos": CAKE, "size": [2.6, 0.5, 1.6], "color": "#efe4cf"},
    {"shape": "box", "pos": [6.2, 4.02, -4.52], "size": [2.0, 0.2, 0.18], "color": "#2b2622"},
]}
CUP_VFX = {"type": "props", "items": [
    {"shape": "cyl", "pos": [-3.1, 3.3, -4.2], "size": [0.45, 0.6], "color": "#e8e2d6"},
]}
SEAM_VFX = {"type": "props", "items": [
    {"shape": "box", "pos": [0.0, 0.06, -4.2], "size": [3.2, 0.16, 6.0], "color": "#14120f"},
    {"shape": "box", "pos": [0.0, 0.10, -4.2], "size": [1.5, 0.20, 6.6], "color": "#080706"},
]}
# the thing coming out of the ground: a huge grey slab, tilted, half buried
SLAB_VFX = {"type": "props", "items": [
    {"shape": "box", "pos": SLAB, "size": [11, 15, 1.3], "color": "#6e6a66", "rotY": -10, "rotZ": 4},
    {"shape": "box", "pos": [-2.2, 12.4, -4.1], "size": [7.5, 2.4, 2.2], "color": "#625e5a", "rotY": -10, "rotZ": -16},
    {"shape": "box", "pos": [2.6, 12.8, -4.1], "size": [3.4, 1.8, 1.9], "color": "#6a6662", "rotY": -10, "rotZ": 22},
    {"shape": "box", "pos": HANDLE, "size": [1.3, 0.4, 0.5], "color": "#c9a24a", "glow": 1.1, "rotZ": 4},
    {"shape": "box", "pos": [-3.9, 4.35, -4.0], "size": [0.3, 1.1, 0.4], "color": "#c9a24a", "glow": 0.9},
]}
ROPE_TAUT = {"type": "props", "items": [
    {"shape": "cyl", "pos": [-1.4, 3.4, -3.0], "size": [0.13, 9], "color": "#c9b48a", "rotX": 62},
]}
ROPE_DOWN = {"type": "props", "items": [
    {"shape": "cyl", "pos": [-1.6, 0.2, -1.6], "size": [0.12, 5], "color": "#c9b48a", "rotZ": 88, "rotY": 30},
]}
BOWL_VFX = {"type": "props", "items": [
    {"shape": "box", "pos": [0.9, 3.55, -2.95], "size": [0.55, 0.10, 0.42], "color": "#f2ead8", "rotY": 18},
    {"shape": "box", "pos": [1.15, 3.55, -2.78], "size": [0.5, 0.10, 0.4], "color": "#e8dcc4", "rotY": -26},
    {"shape": "box", "pos": [1.05, 3.62, -3.05], "size": [0.5, 0.10, 0.4], "color": "#f6efdd", "rotY": 44},
]}
SPLINTERS = {"type": "props", "items": [
    {"shape": "box", "pos": [0.6, 0.5, -2.4], "size": [1.4, 0.18, 0.22], "color": "#c8a878", "rotY": 32},
    {"shape": "box", "pos": [1.2, 0.4, -2.9], "size": [1.1, 0.16, 0.2], "color": "#b89868", "rotY": -44},
    {"shape": "box", "pos": [-0.2, 0.45, -3.2], "size": [0.9, 0.14, 0.18], "color": "#c8a878", "rotY": 76},
]}


def V(*items):
    return {"type": "props", "items": list(items)}


def POST(**over):
    """a complete post block: lookOverrides replaces the whole "post" key, never merges into it"""
    p = {"toneMapping": "none", "exposure": 1,
         "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.9},
         "ao": {"radius": 1.5, "intensity": 1},
         "grade": {"saturation": 1, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}
    p.update(over)
    return p


SC = {}

SC["street"] = dict(
    set="fireStreet", look="DAY_SUN", setParams={"bowls": None},
    lookOverrides={"fog": {"color": "#c4d2ec", "density": 0.0028}},
    shadow={"focus": [-2, 0, -4], "extent": 34}, props=STREET_PROPS,
    crowd={"palette": "fire", "count": 12, "area": [4.0, -13, 9.5, -6], "walk": 0.4, "mood": "calm", "seed": 3},
)
SC["kitchen"] = dict(
    set="kitchen", look="INTERIOR_NEUTRAL",
    setParams={"table": {"x": -3.4, "z": -3.0, "yaw": 0, "length": 6.6, "width": 2.4, "height": 3.0, "color": "#c8a468"},
               "chairs": [{"x": -3.4, "z": 0.2, "yaw": 180}]},
    lookOverrides={"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.9},
                              "key": {"color": "#fff0dc", "intensity": 1.8, "from": [0.5, 0.8, 0.7], "shadow": True}}},
    shadow={"focus": [-3.4, 0, -4.0], "extent": 20},
    props=[{"prop": "shelf", "at": [-10.5, -8.5]}, {"prop": "chair", "at": [0.2, -1.6], "yaw": 200}],
    crowd=None,
)
SC["yard"] = dict(
    set="tabletPlaza", look="DAY_COOL",
    lookOverrides={"fog": {"color": "#c8d4e4", "density": 0.0026}},
    shadow={"focus": [0, 0, -8], "extent": 40},
    props=[{"prop": "signBoard", "at": [3.4, -8.0]}, {"prop": "bench", "at": [-5.4, -4.4]}],
    crowd={"palette": "fire", "count": 16, "area": [-4, -10, 5, -4], "mood": "calm", "seed": 7},
)
SC["dusk"] = dict(
    set="fireStreet", look="DUSK_MAGENTA",
    lookOverrides={"fog": {"color": "#8f7f9e", "density": 0.004}},
    shadow={"focus": [0, 0, -4], "extent": 34},
    props=[p for p in STREET_PROPS if p["prop"] in ("streetLamp", "cart", "crate", "sack", "barrel")] + [
        {"prop": "rubble", "at": [0.0, -1.6], "count": 14},
        {"prop": "rubble", "at": [1.8, -2.2], "count": 9},
        {"prop": "bucket", "at": [3.2, 1.2]},
    ],
    crowd={"palette": "fire", "count": 28, "area": [-8, -16, 7, -6], "walk": 0.2, "mood": "worried", "seed": 11},
    vfx=[{"type": "rain", "count": 2400, "box": [26, 20, 20], "centre": [0, 10, 3], "length": 1.1, "opacity": 0.5}],
    sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}],
)
SC["night"] = dict(
    set="fireStreet", look="NIGHT_EMBER",
    lookOverrides={"post": POST(bloom={"strength": 0.35, "radius": 0.7, "threshold": 0.85})},
    shadow={"focus": [-1, 0, -4], "extent": 34},
    props=NIGHT_PROPS,
    crowd={"palette": "fire", "count": 24, "area": [4.5, -10, 10, -2], "mood": "panic", "seed": 5},
    vfx=[SLAB_VFX, {"type": "embers", "count": 240, "box": [40, 20, 30], "centre": [0, 8, -4], "size": 0.16}],
    sfx=[{"type": "fire", "dur": "shot", "gain": -18}],
)
SC["stairs"] = dict(
    set="fireStreet", look="NIGHT_EMBER",
    lookOverrides={"post": POST(bloom={"strength": 0.35, "radius": 0.7, "threshold": 0.85})},
    shadow={"focus": [0, 0, -5], "extent": 26},
    props=STAIR_PROPS, crowd=None,
    sfx=[{"type": "fire", "dur": "shot", "gain": -24}, {"type": "drip", "dur": "shot", "gain": -22}],
)
SC["below"] = dict(
    set="waterStreet", look="PEACH_HIGHKEY",
    lookOverrides={"fog": {"color": "#e8d9c8", "density": 0.0035},
                   "post": POST(bloom={"strength": 0.3, "radius": 0.8, "threshold": 0.8})},
    shadow={"focus": [0, 0, -12], "extent": 40},
    props=BELOW_PROPS,
    crowd={"palette": "water", "count": 9, "area": [-8, -22, -2, -16], "mood": "calm", "seed": 2},
    sfx=[{"type": "drip", "dur": "shot", "gain": -26}],
)
SC["coda"] = dict(
    set="fireStreet", look="DUSK_MAGENTA", setParams={"bowls": None},
    lookOverrides={"fog": {"color": "#a08a7a", "density": 0.0035},
                   "post": POST(grade={"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0],
                                       "gain": [0.98, 0.96, 0.95], "gamma": 1, "vignette": 0})},
    shadow={"focus": [-2, 0, -4], "extent": 30}, props=STREET_PROPS,
    crowd={"palette": "fire", "count": 12, "area": [4.0, -13, 9.5, -6], "walk": 0.6, "mood": "calm", "seed": 9},
)

# ---- helpers -----------------------------------------------------------------
PAIR = {"neutralTalk": "eyesClosedTalk", "worried": "nervous", "deadpan": "blank", "dotSmile": "happyArcs",
        "smug": "happyArcs", "hollowShock": "blank", "blank": "worried", "creepy": "worried",
        "scream": "hollowShock", "nervous": "worried", "happyArcs": "dotSmile", "eyesClosedTalk": "neutralTalk"}

SHOTS = []


def A(char, x, z, yaw=0, face="neutralTalk", faces=None, clips=None, talk=False, look=None, prop=None,
      to=None, path=None):
    a = {"character": char, "pos": [x, z], "yaw": yaw,
         "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in (faces or [])]}
    if clips:
        a["clips"] = [{"clip": c, "word": w} for w, c in clips]
    if talk:
        a["talk"] = True
    if look:
        a["look"] = look
    if prop:
        a["prop"] = prop
    if to:
        a["to"] = to
    if path:
        a["path"] = [{"word": w, "pos": p} for w, p in path]
    return a


def shot(id, cue, scene, actors, framing, props=None, crowd=None, vfx=None, sfx=None, sound=None, shadow=None):
    sc = SC[scene]
    s = {"id": id, "cue": cue, "set": sc["set"], "look": sc["look"],
         "framing": framing, "actors": actors,
         "props": sc["props"] if props is None else props,
         "shadow": shadow or sc["shadow"], "motionBlur": "auto"}
    if "setParams" in sc:
        s["setParams"] = sc["setParams"]
    if "lookOverrides" in sc:
        s["lookOverrides"] = sc["lookOverrides"]
    c = sc.get("crowd") if crowd is None else crowd
    if c:
        s["crowds"] = [c]
    v = sc.get("vfx") if vfx is None else vfx
    if v:
        s["vfx"] = v if isinstance(v, list) else [v]
    if sfx:
        s["sfx"] = sfx
    if sound:
        s["sound"] = sound
    SHOTS.append(s)


def W(shot_id, cue, focal, yaw=0, dist=1.0, **kw):
    """insert that looks straight at an object"""
    shot(shot_id, cue, kw.pop("scene", "street"), kw.pop("actors", []),
         {"shot": "insert", "focal": focal, "yaw": yaw, "dist": dist}, **kw)


CH = [0.4, -2.2]        # cheese, in front of the list wall, facing the street
DA = [-3.4, -5.0]       # dad, behind the kitchen table
OT = [2.3, -1.7]        # otto

# ================================================================ 1. the world
shot("s01_world", 0, "street", [
    A("cheese", 1.0, -1.8, 20, "deadpan", talk=True, to=[0.4, -2.8]),
    A("otto", 3.0, -1.0, 320, "neutralTalk"),
], {"shot": "wide", "focal": WALL, "yaw": 16})

shot("s02_opens", 8, "street", [
    A("cheese", *CH, 4, "neutralTalk", talk=True),
    A("otto", *OT, 320, "neutralTalk"),
], {"shot": "medium", "yaw": 24}, vfx=[])

shot("s03_asks", 13, "street", [
    A("cheese", *CH, 4, "deadpan", faces=[(16, "blank")], talk=True),
], {"shot": "close", "yaw": 32})

shot("s04_growup", 19, "street", [
    A("cheese", *CH, 8, "deadpan", talk=True),
    A("otto", *OT, 330, "neutralTalk"),
], {"shot": "wide", "yaw": 8})

shot("s05_list", 21, "street", [
    A("cheese", *CH, 12, "neutralTalk", talk=True, look=[-0.04, -0.02]),
], {"shot": "medium", "yaw": 30, "focal": WALL})

shot("s06_everyfamily", 27, "street", [],
      {"shot": "insert", "focal": WALL, "yaw": 4, "dist": 1.15})

shot("s07_oneline", 31, "street", [],
      {"shot": "insert", "focal": WALL_LINE, "yaw": 6, "dist": 0.72})

shot("s08_onthewall", 34, "street", [
    A("cheese", *CH, 8, "deadpan", talk=True, look=[-0.04, 0.0]),
], {"shot": "medium", "yaw": 34, "focal": WALL})

shot("s09_baker", 38, "street", [
    A("baker", 5.6, -3.2, 355, "neutralTalk", prop="tray"),
], {"shot": "medium", "yaw": 18, "focal": CAKE}, vfx=[CAKE_VFX])

shot("s10_cake", 43, "street", [], {"shot": "insert", "focal": CAKE, "yaw": 22, "dist": 0.95},
     vfx=[CAKE_VFX])

shot("s11_justincase", 47, "street", [
    A("baker", 5.6, -3.2, 355, "dotSmile", faces=[(48, "worried")], prop="tray"),
], {"shot": "close", "yaw": 14, "focal": CAKE}, vfx=[CAKE_VFX])

shot("s12_mayor", 50, "street", [
    A("mayor", 7.4, -8.6, 340, "worried", faces=[(54, "neutralTalk")]),
], {"shot": "medium", "yaw": 22})

# ------------------------------------------------------------------ one rule
shot("s13_onerule", 59, "street", [
    A("cheese", *CH, 4, "deadpan", talk=True),
], {"shot": "close", "yaw": 38})

shot("s14_onename", 64, "street", [], {"shot": "insert", "focal": WALL_LINE, "yaw": 8, "dist": 0.9})

shot("s15_nottwo", 69, "street", [
    A("cheese", *CH, 4, "blank", talk=True),
], {"shot": "close", "yaw": 4})

shot("s16_notnone", 71, "street", [
    A("cheese", *CH, 4, "blank", talk=True),
    A("otto", *OT, 320, "worried"),
], {"shot": "wide", "yaw": 20})

# ------------------------------------------------------------- the blank line
shot("s17_weird", 73, "street", [
    A("cheese", *CH, 16, "worried", talk=True, to=[0.2, -2.6]),
], {"shot": "medium", "yaw": 28})

shot("s18_blank", 78, "street", [], {"shot": "insert", "focal": WALL_BLANK, "yaw": 2, "dist": 0.8})

shot("s19_notworn", 83, "street", [
    A("cheese", 0.2, -2.6, 12, "worried", talk=True, look=[-0.05, -0.01]),
], {"shot": "close", "yaw": 34})

shot("s20_blank2", 86, "street", [], {"shot": "insert", "focal": WALL_BLANK, "yaw": 2, "dist": 0.55})

shot("s21_nevercut", 87, "street", [
    A("cheese", 0.2, -2.6, 8, "nervous", faces=[(90, "blank")], talk=True, look=[-0.05, -0.02]),
    # cheese reaches toward the blank stone
], {"shot": "medium", "yaw": 40, "focal": WALL_BLANK, "dist": 0.95})

# --------------------------------------------------------------- the Quills
shot("s22_youngest", 93, "street", [
    A("cheese", *CH, 4, "smug", faces=[(96, "deadpan")], talk=True, clips=[(93, "shrugOut")]),
], {"shot": "medium", "yaw": 24})

shot("s23_fivegen", 99, "street", [
    A("cheese", *CH, 6, "deadpan", talk=True),
    A("otto", *OT, 330, "neutralTalk"),
], {"shot": "wide", "focal": WALL, "yaw": 24})

shot("s24_spell", 104, "street", [
    A("cheese", *CH, 6, "deadpan", faces=[(107, "worried")], talk=True),
], {"shot": "medium", "yaw": 32})

shot("s25_newkid", 110, "street", [
    A("cheese", *CH, 6, "blank", talk=True),
    A("otto", 2.9, -0.8, 300, "laugh", clips=[(110, "pointUp")]),
], {"shot": "wide", "yaw": 14}, crowd={"palette": "fire", "count": 12, "area": [4.0, -13, 9.5, -6],
                                       "walk": 0.8, "mood": "calm", "seed": 9})

shot("s26_lived", 116, "street", [
    A("cheese", *CH, 4, "deadpan", faces=[(119, "blank")], talk=True),
], {"shot": "close", "yaw": 30})

# -------------------------------------------------------- otto's line, smudge
shot("s27_otto", 122, "street", [
    A("otto", -1.2, -2.4, 340, "neutralTalk", clips=[(122, "pointUp")]),
    A("cheese", 1.4, -2.2, 320, "worried"),
], {"shot": "medium", "yaw": 26, "focal": WALL})

shot("s28_deep", 127, "street", [], {"shot": "insert", "focal": WALL_LINE, "yaw": 12, "dist": 0.62})

shot("s29_smudge", 134, "street", [
    A("cheese", 0.2, -2.6, 10, "worried", faces=[(136, "blank")], talk=True),
], {"shot": "close", "yaw": 32})

# ------------------------------------------------------------- the register
shot("s30_register", 138, "yard", [
    A("teacher", -0.8, -1.6, 340, "neutralTalk", faces=[(141, "worried")], prop="tray"),
    A("cheese", 1.6, -0.8, 310, "blank"),
    A("otto", 3.0, -1.4, 330, "neutralTalk"),
], {"shot": "medium", "yaw": 26})

shot("s31_stops", 144, "yard", [
    A("teacher", -0.8, -1.6, 340, "worried", prop="tray"),
    A("cheese", 1.6, -0.8, 310, "blank"),
], {"shot": "close", "yaw": 24})

shot("s32_word", 149, "yard", [
    A("cheese", 1.6, -0.8, 300, "blank", faces=[(152, "worried")]),
], {"shot": "close", "yaw": 34})

# ------------------------------------------------------------------ kitchen
shot("s33_dad", 156, "kitchen", [
    A("dad", *DA, 0, "dotSmile", faces=[(159, "neutralTalk")], talk=True),
    A("cheese", -0.6, -1.4, 210, "neutralTalk"),
], {"shot": "medium", "yaw": 30}, vfx=[CUP_VFX])

shot("s34_sound", 160, "kitchen", [
    A("dad", *DA, 0, "neutralTalk", talk=True),
], {"shot": "close", "yaw": 18})

shot("s35_keeps", 166, "kitchen", [
    A("dad", *DA, 0, "dotSmile", talk=True),
    A("cheese", -0.6, -1.4, 200, "neutralTalk"),
], {"shot": "medium", "yaw": 344, "focal": [DA[0], 3.0, DA[1]]})

shot("s36_riddle", 169, "kitchen", [
    A("cheese", -0.6, -1.4, 205, "deadpan", faces=[(172, "blank")], talk=True),
], {"shot": "close", "yaw": 32})

shot("s37_isnt", 175, "kitchen", [
    A("dad", *DA, 0, "blank", faces=[(176, "dotSmile")]),
], {"shot": "medium", "yaw": 22})

# -------------------------------------------------------------- the turn, dusk
shot("s38_year", 177, "dusk", [
    A("cheese", 0.8, 0.6, 350, "blank", faces=[(180, "worried")], talk=True),
    A("otto", -3.0, 1.4, 20, "worried"),
], {"shot": "wide", "yaw": 18},
     sfx=[{"type": "rain_light", "dur": "shot", "gain": -14},
          {"type": "riser_fear", "at": 0, "gain": -12, "lead": 1.2}])

shot("s39_seam", 182, "dusk", [], {"shot": "insert", "focal": SEAM, "yaw": 14, "dist": 0.95},
     vfx=[SEAM_VFX, SC["dusk"]["vfx"][0]],
     sfx=[{"type": "rain_light", "dur": "shot", "gain": -14},
          {"type": "riser_burst", "at": 0, "gain": -10}])

shot("s40_opened", 188, "dusk", [
    A("cheese", 1.4, 1.2, 190, "worried", to=[0.9, -0.6]),
], {"shot": "wide", "focal": SEAM, "yaw": 34})

shot("s41_cameup", 192, "dusk", [
    A("cheese", 0.9, -0.6, 20, "worried", faces=[(194, "hollowShock")], talk=True),
], {"shot": "medium", "yaw": 30, "focal": SEAM})

# ------------------------------------------------------------- the grey shape
shot("s42_grey", 196, "night", [], {"shot": "insert", "focal": SLAB, "yaw": 2, "dist": 0.85},
     vfx=[SLAB_VFX], sfx=[{"type": "whoosh_air", "at": 0, "gain": -12}])

shot("s43_screamed", 203, "night", [
    A("cheese", 1.6, 1.2, 350, "scream", faces=[(204, "hollowShock")]),
], {"shot": "wide", "yaw": 16}, crowd={"palette": "fire", "count": 24, "area": [4.5, -10, 10, -2],
                                       "mood": "panic", "walk": 0.9, "seed": 5},
     sfx=[{"type": "crowd_panic", "at": 0, "gain": -8}])

shot("s44_otto_rope", 205, "night", [
    A("otto", -0.6, 0.4, 350, "worried", faces=[(207, "hollowShock")], clips=[(205, "castForward")]),
], {"shot": "medium", "yaw": 26})

shot("s45_taut", 208, "night", [], {"shot": "insert", "focal": [-1.4, 3.6, -2.8], "yaw": 28, "dist": 0.9},
     vfx=[ROPE_TAUT, SLAB_VFX])

shot("s46_slid", 211, "night", [], {"shot": "insert", "focal": [-1.6, 0.4, -1.6], "yaw": 24, "dist": 0.8},
     vfx=[ROPE_DOWN])

shot("s47_baker_cart", 215, "night", [
    A("baker", -5.2, -1.6, 330, "worried", faces=[(217, "scream")], clips=[(215, "reachForward")]),
], {"shot": "medium", "yaw": 24})

shot("s48_cartover", 219, "night", [
    A("baker", -4.6, -1.2, 320, "worried"),
], {"shot": "wide", "yaw": 14}, props=NIGHT_PROPS + [{"prop": "cart", "at": [-1.2, -3.4], "yaw": 72, "scale": 1.1}])

shot("s49_splinters", 223, "night", [], {"shot": "insert", "focal": [0.4, 0.6, -2.8], "yaw": 18, "dist": 0.9},
     vfx=[SPLINTERS])

shot("s50_mayor_list", 230, "night", [
    A("mayor", 1.8, 0.4, 350, "worried", faces=[(233, "neutralTalk")], clips=[(230, "presentPlate")]),
], {"shot": "medium", "yaw": 24})

shot("s51_stopped", 238, "night", [
    A("mayor", 1.8, 0.4, 350, "blank", faces=[(240, "worried")]),
], {"shot": "close", "yaw": 22})

# ----------------------------------------------------------------- the handle
shot("s52_sawit", 242, "night", [
    A("cheese", 1.2, 0.8, 355, "blank", faces=[(244, "worried")], talk=True, look=[0.0, 0.05]),
], {"shot": "close", "yaw": 26})

shot("s53_notfist", 246, "night", [], {"shot": "insert", "focal": [-2.2, 11.6, -4.0], "yaw": 4, "dist": 1.15},
     vfx=[SLAB_VFX])

shot("s54_ahandle", 249, "night", [], {"shot": "insert", "focal": HANDLE, "yaw": 2, "dist": 0.45},
     vfx=[SLAB_VFX], sfx=[{"type": "fire", "dur": "shot", "gain": -18},
                          {"type": "click", "at": 0, "gain": -3}])

shot("s55_brass", 251, "night", [], {"shot": "insert", "focal": HANDLE, "yaw": 8, "dist": 0.85},
     vfx=[SLAB_VFX])

shot("s56_house", 255, "night", [
    A("cheese", 1.2, 0.8, 350, "hollowShock", faces=[(259, "blank")]),
], {"shot": "wide", "focal": SLAB, "yaw": 30, "dist": 1.15}, vfx=[SLAB_VFX])

shot("s57_eatus", 262, "night", [
    A("cheese", 1.2, 0.8, 355, "worried", faces=[(265, "blank")], talk=True),
], {"shot": "medium", "yaw": 30})

shot("s58_collect", 269, "night", [
    A("cheese", 1.2, 0.8, 355, "blank", faces=[(271, "deadpan")], talk=True),
], {"shot": "close", "yaw": 28})

# ------------------------------------------------------------------- the bowl
shot("s59_bowlround", 275, "night", [
    A("mayor", 1.0, 0.6, 350, "worried", faces=[(277, "blank")], prop="bucket"),
], {"shot": "medium", "yaw": 26}, props=NIGHT_PROPS + [{"prop": "stool", "at": [1.0, -2.9]},
                                                        {"prop": "bucket", "at": [1.0, -2.9], "y": 2.0}],
     vfx=[BOWL_VFX])

shot("s60_slips", 279, "night", [], {"shot": "insert", "focal": BOWL, "yaw": 18, "dist": 0.75},
     vfx=[BOWL_VFX])

shot("s61_mine", 284, "night", [], {"shot": "insert", "focal": BOWL, "yaw": 16, "dist": 0.45},
     vfx=[BOWL_VFX])

shot("s62_first", 286, "night", [
    A("cheese", 0.6, 0.8, 355, "hollowShock", faces=[(287, "blank")], talk=True),
], {"shot": "close", "yaw": 30})

# ------------------------------------------------------------------- running
shot("s63_iran", 288, "night", [
    A("cheese", 2.4, 0.4, 200, "worried", clips=[(288, "runLeaning")], to=[0.6, -2.2]),
], {"shot": "wide", "yaw": 40})

shot("s64_folded", 290, "night", [
    A("cheese", 1.6, 0.2, 190, "worried", faces=[(296, "blank")], clips=[(290, "runLeaning")],
      path=[(290, [1.6, 0.2]), (297, [0.2, -3.0])]),
], {"shot": "wide", "yaw": 66, "dolly": "still"})

shot("s65_blanket", 298, "night", [
    A("cheese", 0.2, -3.0, 185, "blank", faces=[(300, "worried")], talk=True),
], {"shot": "medium", "yaw": 48})

shot("s66_otto_grabs", 302, "night", [
    A("otto", 0.8, -1.0, 330, "worried", clips=[(302, "reachForward")]),
    A("cheese", -1.0, -2.8, 20, "worried"),
], {"shot": "medium", "yaw": 30})

shot("s67_nototto", 306, "night", [
    A("cheese", -1.0, -2.8, 25, "deadpan", faces=[(308, "blank")], talk=True),
], {"shot": "close", "yaw": 34})

shot("s68_wentdown", 311, "stairs", [
    A("cheese", 0.0, -2.4, 180, "worried", faces=[(313, "blank")], to=[0.0, -3.4]),
], {"shot": "wide", "yaw": 12}, vfx=[V({"shape": "box", "pos": [0, 0.04, -9.0], "size": [8, 0.2, 9], "color": "#0c0b0a"})])

# ------------------------------------------------------------------- stairs
shot("s69_swept", 315, "stairs", [], {"shot": "insert", "focal": [0.0, 0.9, -6.6], "yaw": 8, "dist": 0.95},
     vfx=[V({"shape": "box", "pos": [0, 0.04, -9.0], "size": [8, 0.2, 9], "color": "#0c0b0a"})])

shot("s70_lamps", 319, "stairs", [
    A("cheese", 0.0, -3.4, 180, "blank"),
], {"shot": "wide", "yaw": 6, "focal": [0.0, -1.0, -9.0]})

shot("s71_below", 322, "below", [
    A("cheese", 0.4, -8.0, 0, "blank", faces=[(325, "worried")], to=[0.4, -11.5]),
], {"shot": "wide", "yaw": 16})
# ... arrival continues below

shot("s72_newer", 328, "below", [
    A("cheese", 0.4, -11.5, 355, "worried", faces=[(331, "blank")]),
], {"shot": "medium", "yaw": 40, "focal": BELOW_WALL})

# ------------------------------------------------------------ the wall of names
shot("s73_names", 334, "below", [
    A("cheese", 0.4, -11.5, 355, "blank"),
], {"shot": "wide", "focal": BELOW_WALL, "yaw": 10})

shot("s74_hundreds", 339, "below", [], {"shot": "insert", "focal": BELOW_NAMES, "yaw": 2, "dist": 1.25})

shot("s75_gaveback", 342, "below", [], {"shot": "insert", "focal": [-4.0, 3.4, -16.28], "yaw": 4, "dist": 0.9})

shot("s76_walking", 345, "below", [
    A("cheese", 0.4, -12.2, 350, "blank", faces=[(347, "worried")], to=[1.0, -13.4]),
], {"shot": "medium", "yaw": 28})

shot("s77_found", 348, "below", [
    A("cheese", 1.0, -13.4, 340, "worried", faces=[(350, "blank")], talk=True, look=[0.0, -0.04]),
], {"shot": "close", "yaw": 30})

shot("s78_quill", 352, "below", [], {"shot": "insert", "focal": BELOW_MARK, "yaw": 2, "dist": 0.5},
     sound="hit")

shot("s79_carved", 353, "below", [], {"shot": "insert", "focal": BELOW_MARK, "yaw": 10, "dist": 0.38})

shot("s80_dated", 355, "below", [
    A("cheese", 1.0, -13.4, 335, "blank", faces=[(357, "worried")]),
], {"shot": "medium", "yaw": 32, "focal": BELOW_MARK})

# ------------------------------------------------------------------- the keeper
shot("s81_woman", 360, "below", [
    A("keeper", 4.0, -12.4, 205, "dotSmile"),
    A("cheese", 1.4, -13.2, 320, "blank"),
], {"shot": "wide", "yaw": 22})

shot("s82_satunder", 366, "below", [
    A("keeper", 4.0, -12.4, 200, "dotSmile", faces=[(368, "neutralTalk")]),
], {"shot": "medium", "yaw": 30, "focal": BELOW_MARK})

shot("s83_took", 371, "below", [
    A("keeper", 4.0, -12.4, 200, "neutralTalk", faces=[(373, "dotSmile")], talk=True),
], {"shot": "close", "yaw": 26})

shot("s84_shesaid", 375, "below", [
    A("keeper", 4.0, -12.4, 195, "dotSmile"),
    A("cheese", 1.6, -13.2, 305, "blank", faces=[(376, "smug")]),
], {"shot": "medium", "yaw": 18})

# --------------------------------------------------------------------- coda
shot("s85_ikeep", 377, "below", [
    A("cheese", 1.2, -12.6, 350, "neutralTalk", talk=True),
    A("keeper", 4.0, -12.4, 195, "dotSmile"),
], {"shot": "medium", "yaw": 24, "focal": BELOW_WALL})

shot("s86_everyday", 382, "below", [
    A("cheese", 1.2, -12.6, 350, "neutralTalk", talk=True, to=[0.6, -14.0]),
], {"shot": "insert", "focal": [-4.0, 5.4, -16.28], "yaw": 6, "dist": 1.05})

shot("s87_say", 390, "below", [
    A("cheese", 0.6, -14.0, 350, "deadpan", faces=[(392, "dotSmile")], talk=True),
], {"shot": "medium", "yaw": 30})

shot("s88_quiet", 393, "below", [
    A("cheese", 0.6, -14.0, 350, "dotSmile", talk=True),
], {"shot": "close", "yaw": 32})

shot("s89_above", 399, "coda", [
    A("cheese", 1.2, 1.0, 20, "dotSmile"),
], {"shot": "medium", "yaw": 22, "focal": WALL})

shot("s90_dadright", 402, "coda", [
    A("cheese", 0.4, -2.2, 8, "dotSmile", faces=[(404, "happyArcs")], talk=True),
], {"shot": "medium", "yaw": 26})

shot("s91_sound", 406, "coda", [
    A("cheese", 0.4, -2.2, 8, "happyArcs", talk=True),
], {"shot": "close", "yaw": 30})

shot("s92_newkid", 411, "coda", [
    A("cheese", 0.4, -2.2, 8, "dotSmile", faces=[(413, "smug")], talk=True),
    A("otto", 2.6, -0.6, 300, "neutralTalk", to=[3.4, 0.4]),
], {"shot": "wide", "yaw": 14})

shot("s93_downhere", 419, "below", [
    A("cheese", 0.8, -13.6, 350, "smug", faces=[(421, "happyArcs")], talk=True),
    A("keeper", 4.0, -12.4, 195, "dotSmile"),
], {"shot": "medium", "yaw": 22})

shot("s94_exactly", 424, "below", [], {"shot": "wide", "focal": BELOW_WALL, "yaw": 6, "dist": 1.2})

# ---- a second expression on long shots, so faces do not sit still ------------
for i, s in enumerate(SHOTS):
    nxt = SHOTS[i + 1]["cue"] if i + 1 < len(SHOTS) else len(WORDS) - 1
    frames = fr(nxt) - fr(s["cue"])
    if frames < 48:
        continue
    for a in s["actors"]:
        if len(a.get("faces", [])) == 1:
            f = a["faces"][0]["v"]
            if f in PAIR:
                a["faces"].append({"f": round(frames * 0.55), "v": PAIR[f]})

story = {
    "audio": "audio/name-door.wav",
    "width": 1080, "height": 1920,
    "names": ["Quills", "Quill", "Otto", "New", "Kid", "Dad", "Cheese"],
    "sfx": [],
    "endHoldFrames": 34,
    "shots": SHOTS,
}
(D / "story.json").write_text(json.dumps(story, indent=1), encoding="utf-8")
lens = []
for i, s in enumerate(SHOTS):
    nxt = SHOTS[i + 1]["cue"] if i + 1 < len(SHOTS) else len(WORDS) - 1
    lens.append((fr(nxt) - fr(s["cue"])) / FPS)
print(f"{len(SHOTS)} shots, total {sum(lens):.1f}s, mean {sum(lens)/len(lens):.2f}s, "
      f"min {min(lens):.2f}s, max {max(lens):.2f}s")
