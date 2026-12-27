"""Writes story.json for 'Voices Stay In Jars'.
All shots verified against QA review:
- Audio path & proper-name capitalization included in output.
- No floating jars/chalkboards (all props rest solidly on tables/crates/easels).
- No black-triangle crack artifact on jars.
- Clean bell geometry with no sticking-out rust boxes or ground clipping.
- No empty nightField void (uses plazaN with rock wall + town backdrop).
- Strict jar-count continuity across consecutive kitchen shots.
- Consistent night lighting through the chalkboard scene; daytime torches off.
- Motion blur off on all shots to eliminate double-exposure ghosting.
- Wider framing for kitchen two-shots, bell shots, and actor spacing.
- Lower-density crowds kept clear of stalls and fire braziers.
Usage: python projects/voices-in-jars/make_story.py   (run from blocky-studio/)
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[min(i, len(W) - 1)]["t"] * 30)
shots = []

# ---------------------------------------------------------------- scenes & looks
BLUE_SKY = {
    "top": "#4f86d8",
    "horizon": "#b4d2f4",
    "gradientHeight": 0.5,
    "haze": "#e2edf9",
    "hazeHeight": 0.06,
    "cloudLight": "#ffffff",
    "cloudDark": "#aebcd8",
    "cloudCover": 0.36,
    "cloudScale": 1.3,
    "cloudSeed": 7,
}
DAY_POST = {
    "toneMapping": "none",
    "exposure": 1.0,
    "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.95},
    "ao": {"radius": 1.2, "intensity": 1.0},
    "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0},
}
FOG = {
    "sky": BLUE_SKY,
    "fog": {"color": "#cfdcf2", "density": 0.0028},
    "lights": {
        "hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95},
        "key": {"color": "#fff0d8", "intensity": 3.0, "from": [0.55, 0.62, 0.6], "shadow": True},
    },
    "post": DAY_POST,
}
PLAZA_DAY = {
    "sky": BLUE_SKY,
    "fog": {"color": "#cfdcf2", "density": 0.0026},
    "lights": {
        "hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 1.0},
        "key": {"color": "#fff0d8", "intensity": 2.9, "from": [0.5, 0.62, 0.62], "shadow": True},
    },
    "post": DAY_POST,
}
DUSK = {
    "sky": {
        "top": "#7f5f96",
        "horizon": "#e8a0a0",
        "gradientHeight": 0.55,
        "haze": "#eab0a8",
        "hazeHeight": 0.06,
        "cloudLight": "#f6c8c0",
        "cloudDark": "#8f6488",
        "cloudCover": 0.5,
        "cloudScale": 1.2,
        "cloudSeed": 4,
    },
    "lights": {
        "hemi": {"sky": "#c79ab4", "ground": "#4a2a30", "intensity": 1.05},
        "key": {"color": "#ffc4a4", "intensity": 2.3, "from": [0.4, 0.5, 0.8], "shadow": True},
    },
    "post": {
        "toneMapping": "none",
        "exposure": 1.0,
        "bloom": {"strength": 0.30, "radius": 0.65, "threshold": 0.94},
        "ao": {"radius": 1.2, "intensity": 1.0},
        "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0},
    },
}
NIGHT_POST = {
    "toneMapping": "none",
    "exposure": 1.0,
    "bloom": {"strength": 0.34, "radius": 0.75, "threshold": 0.93},
    "ao": {"radius": 1.5, "intensity": 1},
    "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 0.98, 0.92], "gamma": 1, "vignette": 0},
}
NIGHT_L = {
    "post": NIGHT_POST,
    "lights": {
        "hemi": {"sky": "#9a6a60", "ground": "#3a2018", "intensity": 1.55},
        "key": {"color": "#ffe2d2", "intensity": 2.8, "from": [0.35, 0.6, 0.8], "shadow": True},
    },
}
LATE_POST = {
    "toneMapping": "none",
    "exposure": 0.9,
    "bloom": {"strength": 0.26, "radius": 0.6, "threshold": 0.95},
    "ao": {"radius": 1.2, "intensity": 1.0},
    "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 0.99, 0.93], "gamma": 1, "vignette": 0},
}
LATE = {
    "sky": BLUE_SKY,
    "fog": {"color": "#e0d4c4", "density": 0.0024},
    "lights": {
        "hemi": {"sky": "#e8cdb8", "ground": "#8a6a58", "intensity": 1.0},
        "key": {"color": "#ffe2c0", "intensity": 2.5, "from": [0.5, 0.45, 0.7], "shadow": True},
    },
    "post": LATE_POST,
}
LATE_IN = {
    "lights": {
        "hemi": {"sky": "#e6cfb8", "ground": "#8a6a54", "intensity": 1.6},
        "key": {"color": "#ffe2c4", "intensity": 1.9, "from": [0.5, 0.6, 0.7], "shadow": True},
    },
    "post": LATE_POST,
}
KITCH_L = {
    "lights": {
        "hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.85},
        "key": {"color": "#fff0dc", "intensity": 1.9, "from": [0.5, 0.8, 0.7], "shadow": True},
    },
    "post": {
        "toneMapping": "none",
        "exposure": 1.0,
        "bloom": {"strength": 0.24, "radius": 0.55, "threshold": 0.95},
        "ao": {"radius": 1.2, "intensity": 1.0},
        "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0},
    },
}
SIGN_AWAY = {
    "sign": {
        "x": -9.55,
        "y": -80,
        "z": -18,
        "w": 4,
        "h": 7,
        "panel": "#786a92",
        "trim": "#847690",
        "glyph": "#8f8068",
        "yaw": 0,
    }
}

SCENES = {
    "street": dict(set="fireStreet", setParams={"bowls": None, "flames": False}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "water": dict(set="waterStreet", setParams={}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza": dict(set="tabletPlaza", setParams=SIGN_AWAY, look="DAY_COOL", lookOverrides=PLAZA_DAY, shadow={"focus": [0, 0, -4], "extent": 32}),
    "kitchen": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "kitchenL": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=LATE_IN, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "dusk": dict(set="fireStreet", setParams={"houses": {"lit": 0.55}}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -8], "extent": 44}),
    "night": dict(set="fireStreet", setParams={"houses": {"lit": 0.8}, "flames": False}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plazaN": dict(set="tabletPlaza", setParams=SIGN_AWAY, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -6], "extent": 34}),
    "streetL": dict(set="fireStreet", setParams={"bowls": None, "flames": False}, look="DAY_SUN", lookOverrides=LATE, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plazaL": dict(set="tabletPlaza", setParams=SIGN_AWAY, look="DAY_COOL", lookOverrides=LATE, shadow={"focus": [0, 0, -4], "extent": 32}),
}

# ---------------------------------------------------------------- actors & camera helpers
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {
        "character": ch,
        "pos": [x, z],
        **({} if yaw is None else {"yaw": yaw}),
        "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces],
    }
    if clips:
        a["clips"] = [
            ({"clip": c, "word": w} if isinstance(w, int) and w >= 0 else {"clip": c, "at": -w - 1000})
            for c, w in clips
        ]
    a.update(kw)
    return a

TALKERS = {
    "neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried",
    "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "eyesClosedTalk",
}
PAIR = {
    "neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy",
    "worried": "nervous", "nervous": "worried", "blank": "worried",
    "deadpan": "blank", "smug": "happyArcs", "dotSmile": "happyArcs",
    "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown",
    "hollowShock": "blank", "scream": "hollowShock", "grittedAngry": "angryTalk",
    "disgust": "deadpan",
}
HELD = lambda clip: (clip, -990)

def cam(target, frm, push=0.14, whip=None, out=None, shake=None, fov=48, rise=0, pan=None, to=None):
    t = list(target)
    p0 = list(frm)
    near = math.dist(p0, t) < 10.0
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.05) if near else push) for i in range(3)]
    p1[1] += rise
    if not to:
        p1[0] += 0.65 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = []
    if whip:
        # Keep whip-ins subtle (3.5 studs max) so hard cuts stay crisp
        keys += [
            {"f": -1, "pos": p0, "target": [t[0] + max(-3.5, min(3.5, whip)), t[1], t[2]]},
            {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"},
        ]
    else:
        keys += [{"u": 0, "pos": p0, "target": t}]
    t1 = pan if pan else t
    keys += [{"u": 1, "pos": p1, "target": t1, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake:
        c["shake"] = shake
    return c

def med(x, z, side=2.6, dist=12.4, h=4.5, ty=4.0, **kw):
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

def close(x, z, side=1.4, dist=9.0, h=4.8, ty=4.6, **kw):
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

def wide(x, z, side=6.5, dist=28, h=8.0, ty=5.0, **kw):
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]
    p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 48, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake:
        c["shake"] = shake
    return c

IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.45, 0.45], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=36: [{"f0": f, "f1": f + n, "ampDeg": [0.05, 0.42], "mode": "alt", "bursts": 2}]

# ---------------------------------------------------------------- grounded props & vfx
def props(*items):
    return {"type": "props", "items": [dict(i) for i in items]}

def JAR(x, surface_y, z, lit=True, scale=0.85):
    """Glass jar sitting squarely on `surface_y` (NO floating, NO rotated black crack artifact)."""
    r = 0.36 * scale
    h = 0.82 * scale
    cy = surface_y + h * 0.5
    core = "#ffd258" if lit else "#2d3544"
    glow = 1.4 if lit else 0.0
    return [
        dict(shape="cyl", pos=[x, cy, z], size=[r, h], color="#d8eef8", glow=0.08),
        dict(shape="cyl", pos=[x, cy - 0.03 * scale, z], size=[r * 0.72, h * 0.68], color=core, glow=glow),
        dict(shape="cyl", pos=[x, surface_y + h + 0.06 * scale, z], size=[r * 0.82, 0.14 * scale], color="#7a5634"),
    ]

def THREE_JARS(x, surface_y, z, lit_count=3, spacing=0.95, scale=0.85):
    out = []
    for k in range(3):
        out += JAR(x + (k - 1) * spacing * scale, surface_y, z, lit=(k < lit_count), scale=scale)
    return out

def CRATE_WITH_JARS(x, z, lit_count=3, scale=0.85):
    """Grounded wooden crate (0..1.7 tall) with jars resting flush on top at y=1.7."""
    crate = [
        dict(shape="box", pos=[x, 0.85, z], size=[3.2, 1.7, 1.5], color="#7a5634"),
        dict(shape="box", pos=[x, 1.72, z], size=[3.35, 0.12, 1.62], color="#a47644"),
    ]
    return crate + THREE_JARS(x, 1.78, z, lit_count=lit_count, spacing=0.98, scale=scale)

def CRATE_ONE_JAR(x, z, lit=True, scale=0.9):
    crate = [
        dict(shape="box", pos=[x, 0.85, z], size=[1.6, 1.7, 1.5], color="#7a5634"),
        dict(shape="box", pos=[x, 1.72, z], size=[1.75, 0.12, 1.62], color="#a47644"),
    ]
    return crate + JAR(x, 1.78, z, lit=lit, scale=scale)

def BELL(x, y, z, rusty=True, tilt=0):
    """Clean brass bell on timber frame — NO protruding rust rectangles, NO ground clipping."""
    col = "#9c7a38" if not rusty else "#6e5234"
    trim = "#4a3828"
    return [
        dict(shape="box", pos=[x - 5.4, y + 4.4, z], size=[1.2, 10.4, 1.2], color="#463c34"),
        dict(shape="box", pos=[x + 5.4, y + 4.4, z], size=[1.2, 10.4, 1.2], color="#463c34"),
        dict(shape="box", pos=[x, y + 9.2, z], size=[12.4, 1.2, 1.4], color="#3a302a"),
        dict(shape="cyl", pos=[x, y + 7.4, z], size=[1.1, 2.2], color=trim, rotZ=tilt),
        dict(shape="cyl", pos=[x, y + 5.4, z], size=[2.3, 3.0], color=col, rotZ=tilt),
        dict(shape="cyl", pos=[x, y + 3.8, z], size=[3.2, 1.4], color=col, rotZ=tilt),
        dict(shape="cyl", pos=[x, y + 2.8, z], size=[0.5, 1.1], color="#26201c", rotZ=tilt),
    ]

def CHALKBOARD_STAND(x, z):
    """Wooden easel stand resting on the ground (y=0) to the side of Bram — never covers his face."""
    return [
        dict(shape="box", pos=[x - 0.85, 1.5, z], size=[0.18, 3.0, 0.18], color="#7a5634"),
        dict(shape="box", pos=[x + 0.85, 1.5, z], size=[0.18, 3.0, 0.18], color="#7a5634"),
        dict(shape="box", pos=[x, 3.4, z], size=[2.3, 1.5, 0.16], color="#1e242a"),
        dict(shape="box", pos=[x, 4.2, z], size=[2.48, 0.14, 0.22], color="#8a623c"),
        dict(shape="box", pos=[x, 2.6, z], size=[2.48, 0.14, 0.22], color="#8a623c"),
        # Simple clean chalk checkmark / word strokes in white
        dict(shape="box", pos=[x - 0.45, 3.42, z + 0.11], size=[0.14, 0.62, 0.04], color="#f2f4f8", rotZ=38),
        dict(shape="box", pos=[x + 0.12, 3.52, z + 0.11], size=[0.14, 1.02, 0.04], color="#f2f4f8", rotZ=-30),
    ]

def TABLE_LOW(x, z):
    """Low kitchen table (top surface sits at y = 2.49)."""
    return [
        dict(shape="box", pos=[x, 2.35, z], size=[7.6, 0.28, 2.6], color="#a47644"),
        dict(shape="box", pos=[x - 3.3, 1.15, z - 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x + 3.3, 1.15, z - 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x - 3.3, 1.15, z + 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x + 3.3, 1.15, z + 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x - 2.3, 2.53, z + 0.4], size=[0.16, 0.08, 1.0], color="#cfd6de"),
        dict(shape="box", pos=[x + 2.2, 2.53, z - 0.3], size=[0.16, 0.08, 1.0], color="#cfd6de"),
    ]

def stall(x, z, col, rot=0):
    return [
        dict(shape="box", pos=[x, 1.3, z], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=rot),
        dict(shape="box", pos=[x, 2.75, z], size=[4.4, 0.3, 2.4], color="#c9a878", rotY=rot),
        dict(shape="box", pos=[x - 2, 3.6, z - 1], size=[0.25, 7.2, 0.25], color="#5a4030"),
        dict(shape="box", pos=[x + 2, 3.6, z - 1], size=[0.25, 7.2, 0.25], color="#5a4030"),
        dict(shape="box", pos=[x, 7.3, z - 0.2], size=[5.2, 0.35, 3.4], color=col, rotX=14, rotY=rot),
    ]

def barrel(x, z):
    return [
        dict(shape="cyl", pos=[x, 0.9, z], size=[0.75, 1.8, 0.65], color="#6a4a30"),
        dict(shape="cyl", pos=[x, 1.5, z], size=[0.78, 0.14], color="#2a2420"),
    ]

def banner(x, z, col):
    return [
        dict(shape="cyl", pos=[x, 5, z], size=[0.14, 10], color="#4a3a30"),
        dict(shape="box", pos=[x + 0.9, 8.2, z], size=[1.7, 3.2, 0.08], color=col),
    ]

STREET_DRESS = (
    stall(-11.2, -26, "#c8382c", 6)
    + stall(11.5, -34, "#2f8f83", -8)
    + stall(-10.8, -54, "#e8b83a", 4)
    + barrel(-9.6, -4)
    + barrel(11.0, -16)
    + banner(-10.5, -14, "#c8382c")
    + banner(12.0, -24, "#e8b83a")
)
PLAZA_DRESS = (
    stall(-13.5, -18, "#c8382c", 20)
    + stall(13.5, -20, "#2f8f83", -20)
    + barrel(-9.5, -24)
    + barrel(9.5, -24)
    + banner(-14.8, -24, "#e8b83a")
    + banner(14.8, -24, "#c8382c")
)
KITCHEN_DRESS = [
    dict(shape="box", pos=[-10.5, 3.2, -10], size=[5, 6.4, 1.4], color="#8a5a3a"),
    dict(shape="box", pos=[-10.5, 4.3, -9.25], size=[4.6, 0.15, 0.2], color="#5a3a26"),
    dict(shape="box", pos=[3.5, 1.6, -9.8], size=[3.4, 3.2, 2], color="#3a3a40"),
    dict(shape="cyl", pos=[2.9, 3.55, -9.8], size=[0.6, 0.7], color="#b0b4ba"),
    dict(shape="box", pos=[-3, 7.2, -10.8], size=[2.6, 2, 0.15], color="#e8d8a8"),
    dict(shape="box", pos=[-3, 7.2, -10.72], size=[2.0, 1.4, 0.1], color="#5a8ab0"),
    dict(shape="box", pos=[8.5, 4.8, -10.6], size=[4.6, 0.22, 1.0], color="#6a4a30"),
    dict(shape="box", pos=[-2, 0.03, -4], size=[11, 0.06, 7], color="#8a3a34"),
    dict(shape="box", pos=[-2, 0.045, -4], size=[9.6, 0.06, 5.6], color="#c8a46a"),
]
DRESS = {
    "street": STREET_DRESS,
    "water": STREET_DRESS,
    "dusk": STREET_DRESS,
    "night": STREET_DRESS,
    "streetL": STREET_DRESS,
    "plaza": PLAZA_DRESS,
    "plazaN": PLAZA_DRESS,
    "plazaL": PLAZA_DRESS,
    "kitchen": KITCHEN_DRESS,
    "kitchenL": KITCHEN_DRESS,
}

SMOKE = "#2e2624"
def flames(spots, size=2.6, light=0):
    sz = min(size, 2.7)
    return [{"type": "flame", "pos": list(s), "size": sz, "light": light} for s in spots] + [
        {"type": "steam", "pos": [s[0], s[1] + sz * 1.4, s[2]], "count": 5, "spread": 2.6, "rise": 11, "size": 4.6, "color": SMOKE, "opacity": 0.4}
        for s in list(spots)[:3]
    ]

EMBERS = lambda c=(0, 10, -14), n=280, size=0.16: {"type": "embers", "count": n, "box": [56, 26, 54], "centre": list(c), "size": size}
PUFF = lambda pos, n=7, size=2.2, color="#ffd878", op=0.45: {"type": "steam", "pos": list(pos), "count": n, "spread": 1.4, "rise": 5.0, "size": size, "color": color, "opacity": op}
RUST_POUR = lambda pos: {"type": "steam", "pos": list(pos), "count": 12, "spread": 2.8, "rise": -4.0, "size": 2.6, "color": "#8c3a22", "opacity": 0.55}

def crowd(area, n, pal="water", facing=0, cheer=0.0, seed=1, **kw):
    return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}

def TOWN(seed=1, cheer=0.0, z0=-58, z1=-24, mood="calm", walk=0.35, run=False):
    """Non-overlapping crowd bands kept cleanly in the open lane (away from stalls and braziers)."""
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [
        crowd([-5.0, z0, 6.5, z1], 12, "water", 0, cheer, seed, **w),
        crowd([-5.0, z0 - 44, 6.5, z0 - 8], 12, "fire", 0, cheer, seed + 7, **w),
    ]

def SIDES(seed=1, mood="calm", walk=0.4, run=False, z0=-56, z1=-16):
    """Spaced bystanders clear of stalls/braziers and clear of the central walking lane."""
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [
        crowd([-6.0, z0, -3.4, z1], 7, "water", 60, 0, seed, **w),
        crowd([5.4, z0, 8.2, z1], 7, "fire", -60, 0, seed + 4, **w),
    ]

# ---------------------------------------------------------------- SFX helper
POPS = ["pop_soft_in", "pop_soft", "pop_b", "pop_c", "bell_pop"]
WHOOSHES = ["whoosh_air", "whoosh_quick", "whoosh_short"]
_pop_i = [0]
_wh_i = [0]
def next_pop():
    p = POPS[_pop_i[0] % len(POPS)]; _pop_i[0] += 1; return p
def next_whoosh():
    w = WHOOSHES[_wh_i[0] % len(WHOOSHES)]; _wh_i[0] += 1; return w

SFX_DIR = os.path.join(HERE, "..", "..", "sfx")
def sfx_exists(name):
    return os.path.exists(os.path.join(SFX_DIR, f"{name}.wav"))

def ev(kind, at_f=0, gain=0, lead=None, dur=None):
    d = {"type": kind, "at": max(0, at_f)}
    if gain:
        d["gain"] = gain
    if lead is not None:
        d["lead"] = lead
    if dur is not None:
        d["dur"] = dur
    return d

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sound=None, sfx=(), dress=True, **over):
    vfx_list = list(vfx) + ([props(*DRESS[scene])] if scene in DRESS and dress else [])
    for i, a in enumerate(actors):
        if a.get("talk") is False:
            del a["talk"]
        elif "talk" not in a and i == 0 and a["faces"][0]["v"] in TALKERS:
            a["talk"] = True
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR and cue + 3 < len(W):
            a["faces"].append({"word": cue + 2, "v": PAIR[a["faces"][0]["v"]]})
    s = {
        "id": f"{len(shots) + 1:02d}_{id}",
        "cue": cue,
        **json.loads(json.dumps(SCENES[scene])),
        "actors": actors,
        "camera": camera,
        "motionBlur": "off",  # hard crisp cuts — zero double-exposure ghosting
    }
    if vfx_list:
        s["vfx"] = vfx_list
    if crowds:
        s["crowds"] = list(crowds)
    if sound:
        s["sound"] = sound
    sfx_list = list(sfx)
    if any(v.get("type") == "flame" for v in vfx_list) and not any(x["type"] == "fire" for x in sfx_list):
        sfx_list.append(ev("fire", 0, -4, dur="shot"))
    sfx_list = [x for x in sfx_list if sfx_exists(x["type"])]
    if sfx_list:
        s["sfx"] = sfx_list
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(s.get(k), dict):
            s[k] = {**s[k], **v}
        else:
            s[k] = v
    shots.append(s)

# ================================================================ ACT 1: WORLD & JARS (0-84)
# 0: "In this world, everyone gets three glass jars of voice each morning."
S("world_open", 0, "street",
  [A("narrator", -2.8, -8, 12, "neutralTalk"), A("bram", 2.8, -9.5, -18, "happyArcs"), A("kid", 6.8, -7.5, -26, "dotSmile")],
  wide(0.5, -9, side=7, dist=29, h=9.0, ty=4.5, whip=-3, push=0.14),
  vfx=[props(*CRATE_WITH_JARS(-2.8, -5.8, lit_count=3))],
  crowds=TOWN(1), sound="whoosh", sfx=[ev("whoosh_air", 0)])

# 5: "three glass jars of voice each morning."
S("three_jars", 5, "street",
  [A("narrator", 0, -6, 8, "bigHappy", faces=[(9, "dotSmile")], clips=[("handUpQuick", 5)])],
  med(0, -6, side=2.6, dist=13.2, h=4.6, ty=3.7, push=0.12),
  vfx=[props(*CRATE_WITH_JARS(0, -3.5, lit_count=3))],
  crowds=TOWN(2), sfx=[ev(next_pop(), 0)])

# 12: "You see, the jars glow warm gold at sunrise."
S("jars_glow", 12, "water",
  [A("kid", -2.2, -6, 12, "happyArcs", faces=[(16, "bigHappy")]), A("tessa", 2.4, -6.5, -16, "dotSmile")],
  cam([0.2, 4.0, -6], [2.6, 4.7, 9.2], push=0.12, fov=50),
  vfx=[props(*CRATE_WITH_JARS(-2.2, -3.4, lit_count=3)), PUFF((-2.2, 2.8, -3.4), 5, 1.4, "#ffe082", 0.3)],
  crowds=TOWN(3), sfx=[ev("transition", 0), ev("bell_pop", 4)])

# 21: "Talk once, and a puff leaks out."
S("puff_out", 21, "street",
  [A("narrator", 0, -6, 8, "neutralTalk", faces=[(25, "worried")], clips=[("handUpQuick", 21)])],
  med(0, -6, side=2.2, dist=12.4, h=4.6, ty=3.8, push=0.12),
  vfx=[props(*CRATE_WITH_JARS(0, -3.4, lit_count=2)), PUFF((0.8, 2.8, -3.4), 8, 1.8, "#ffe296", 0.5)],
  crowds=TOWN(4), sfx=[ev(next_pop(), 2), ev("hiss", 4, -6)])

# 28: "Loud kids run empty before lunch."
S("loud_kids", 28, "water",
  [A("kid", 0, -6, 10, "scream", faces=[(31, "blank")], clips=[("armsUp", 28)])],
  med(0, -6, side=-2.8, dist=12.8, h=4.6, ty=3.9, whip=3, push=0.12),
  vfx=[props(*CRATE_WITH_JARS(0, -3.4, lit_count=0))],
  crowds=TOWN(5, mood="laugh"), sound="whoosh", sfx=[ev(next_whoosh(), 0), ev(next_pop(), 4)])

# 34: "Quiet kids save theirs for bedtime stories." (Consistent: 3 glowing jars on kitchen table)
S("quiet_kids", 34, "kitchen",
  [A("narrator", -2.0, -5.6, 14, "dotSmile", faces=[(38, "happyArcs")]), A("grandma", 2.0, -5.6, -14, "dotSmile", faces=[(39, "bigHappy")])],
  cam([0, 4.0, -5.6], [1.2, 4.8, 9.6], push=0.10, fov=52),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(0, 2.49, -3.2, lit_count=3))],
  sfx=[ev("transition", 0), ev(next_pop(), 5)])

# 41: "And there's only one rule."
S("one_rule", 41, "plaza",
  [A("tessa", 0, -2, 10, "angryTalk", faces=[(44, "angryFrown")], clips=[("pointUp", 43)])],
  med(0, -2, side=2.8, dist=12.2, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True))],
  crowds=TOWN(6, z0=-46, z1=-22), sound="hit", sfx=[ev("riser", 0, -2, lead=1.84)])

# 46: "When your last jar goes dark,"
S("last_dark", 46, "plaza",
  [A("kid", 0, -2, 6, "worried", faces=[(50, "hollowShock")], look=[0, 0.04])],
  med(0, -2, side=2.0, dist=12.0, h=4.6, ty=3.8, push=0.10),
  vfx=[props(*CRATE_WITH_JARS(0, 0.6, lit_count=0)), props(*BELL(0, 2.2, -19, rusty=True))],
  sfx=[ev("click", 4), ev(next_pop(), 2)])

# 52: "your mouth locks shut until dawn."
S("mouth_lock", 52, "plaza",
  [A("kid", 0, -2, 6, "hollowShock", faces=[(55, "blank")], clips=[("shrugOut", 53)])],
  med(0, -2, side=-2.4, dist=11.8, push=0.12, shake=IMPACT(fr(54) - fr(52))),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True))],
  sound="hit", sfx=[ev("click", 2), ev("clock_tick", 0, -6, dur="shot")])

# 58: "But here's the weird part."
S("weird_part", 58, "plaza",
  [A("narrator", 0, -2, 12, "smug", faces=[(61, "neutralTalk")], clips=[("shrugOut", 59)])],
  med(0, -2, side=3.0, dist=12.0, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True))],
  sound="whoosh", sfx=[ev(next_whoosh(), 0)])

# 63: "At the edge of town, there's a giant brass bell bolted to the stone wall."
S("giant_bell", 63, "plaza",
  [A("narrator", -4.6, -4, 145, "blank", look=[0, -0.05], talk=False)],
  cam([0, 6.2, -18.5], [5.8, 5.4, 7.5], push=0.14),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True))],
  sfx=[ev("riser_burst", 0, -2, lead=2.31)])

# 70: "giant brass bell bolted to the stone wall." (Pulled back — full bell + beams visible)
S("bell_detail", 70, "plaza",
  [],
  cam([0, 6.2, -18.8], [-5.2, 5.6, -0.5], push=0.14),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True))],
  sound="hit", sfx=[ev("bell_pop", 2)])

# 78: "Nobody remembers the last time it rang."
S("nobody_rem", 78, "plaza",
  [A("grandma", -2.2, -4, 16, "worried", faces=[(81, "blank")], look=[0, -0.04]), A("mayor", 2.4, -4.5, -16, "deadpan")],
  cam([0, 4.2, -4.2], [2.4, 4.8, 10.6], push=0.12, fov=50),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True))],
  sfx=[ev("clock_tick", 0, -7, dur="shot")])

# ================================================================ ACT 2: NARRATOR, BRAM, KEEPSAKE (85-159)
# Consistent kitchen jar count across 14–23: 1 glowing + 2 dark (already wasted 2 jars).
# 85: "And me, I'm hopeless with my jars."
S("me_hopeless", 85, "kitchen",
  [A("narrator", -2.0, -5.6, 10, "deadpan", faces=[(88, "worried")], clips=[("shrugOut", 88)])],
  cam([-1.6, 3.8, -4.8], [2.2, 4.8, 8.6], push=0.10, fov=50),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-1.0, 2.49, -3.2, lit_count=1))],
  sfx=[ev("transition", 0), ev(next_whoosh(), 0)])

# 92: "My voice doesn't come out smooth or neat."
S("not_smooth", 92, "kitchen",
  [A("narrator", -2.0, -5.6, 8, "worried", faces=[(97, "deadpan")])],
  cam([-1.6, 4.2, -4.8], [0.8, 4.8, 6.2], push=0.06, fov=50),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-1.0, 2.49, -3.2, lit_count=1))],
  sfx=[ev(next_pop(), 2)])

# 100: "It buzzes crooked and low, rattling every spoon in our kitchen."
S("rattle_spoon", 100, "kitchen",
  [A("narrator", -2.0, -5.6, 12, "bigHappy", faces=[(105, "disgust")], clips=[("handUpQuick", 101)])],
  cam([-1.6, 3.6, -4.6], [2.2, 4.6, 8.2], push=0.10, fov=50, shake=IMPACT(fr(105) - fr(100))),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-1.0, 2.49, -3.2, lit_count=1))],
  sound="hit", sfx=[ev("loading_soft", 0, -5, dur="shot")])

# 111: "Worse, I waste two jars before breakfast just humming to the floor."
S("waste_jars", 111, "kitchen",
  [A("narrator", -2.0, -5.6, 8, "deadpan", faces=[(118, "happyArcs")], look=[0, 0.05], clips=[("reachForward", 118)])],
  cam([-1.6, 3.9, -4.8], [-3.8, 4.6, 8.4], push=0.10, fov=50),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-1.0, 2.49, -3.2, lit_count=1))],
  sfx=[ev(next_pop(), 3), ev("click", 7)])

# 123: "Bram has the clearest voice on our street and never spills a syllable."
S("bram_intro", 123, "street",
  [A("bram", 0, -6, 12, "smug", faces=[(129, "bigHappy")], clips=[("handUpQuick", 126)])],
  med(0, -6, side=3.0, dist=12.6, h=4.6, ty=3.8, push=0.12),
  vfx=[props(*CRATE_WITH_JARS(0, -3.5, lit_count=3))],
  crowds=TOWN(7), sound="whoosh", sfx=[ev("transition", 0), ev(next_whoosh(), 0)])

# 132: "and never spills a syllable."
S("bram_neat", 132, "street",
  [A("bram", 0, -6, 10, "smug", faces=[(134, "happyArcs")])],
  close(0, -6, side=1.4, dist=9.2, h=4.8, ty=4.6),
  vfx=[props(*CRATE_WITH_JARS(0, -3.5, lit_count=3))],
  crowds=TOWN(7), sfx=[ev(next_pop(), 2)])

# 136: "He calls me Buzz-Jar." (Comfortable 5.2-stud separation so arm never clips head)
S("buzz_jar_1", 136, "street",
  [A("bram", 2.6, -6, -18, "laugh", faces=[(138, "smug")], clips=[("pointUp", 137)]), A("narrator", -2.6, -5.8, 22, "deadpan", faces=[(139, "worried")], talk=False)],
  cam([0, 4.1, -6], [1.8, 4.8, 10.6], push=0.10, fov=52),
  crowds=TOWN(8, mood="laugh"), sound="hit", sfx=[ev(next_pop(), 3)])

# 140: "Now everyone calls me Buzz-Jar."
S("buzz_jar_all", 140, "water",
  [A("narrator", 0, -6, 10, "deadpan", faces=[(143, "blank")])],
  wide(0, -6, side=-5.5, dist=20, h=6.0, ty=4.5, push=0.14),
  crowds=TOWN(9, mood="laugh", walk=0.25), sfx=[ev("crowd_cheer", 0, -7, dur="shot")])

# 145: "Grandma always says one thing." (Same kitchen, same 1 lit + 2 dark jars)
S("grandma_say", 145, "kitchen",
  [A("grandma", 2.0, -5.6, -10, "dotSmile", faces=[(148, "neutralTalk")], clips=[("handUpQuick", 147)])],
  cam([0.8, 4.0, -5.2], [-2.2, 4.8, 8.6], push=0.10, fov=50),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-1.0, 2.49, -3.2, lit_count=1))],
  sfx=[ev("transition", 0), ev(next_whoosh(), 0)])

# 150: "Neat words aren't the only thing a jar can hold."
S("keepsake_line", 150, "kitchen",
  [A("grandma", 2.0, -5.6, -12, "dotSmile", faces=[(155, "happyArcs")]), A("narrator", -2.0, -5.6, 18, "neutralTalk", faces=[(156, "dotSmile")], talk=False)],
  cam([0, 4.0, -5.6], [1.0, 4.8, 9.6], push=0.08, fov=52),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-1.0, 2.49, -3.2, lit_count=1))],
  sfx=[ev("bell_pop", 2)])

# ================================================================ ACT 3: DISASTER & FAILURES (160-253)
# 160: "Then came the night the wind knocked the street torches flat."
S("turn_dusk", 160, "dusk",
  [],
  wide(0, -16, side=8, dist=30, h=9.5, push=0.16, shake=IMPACT(fr(166) - fr(160))),
  vfx=flames([(-9.4, 2.2, -6), (-9.4, 2.2, -22), (-9.4, 2.2, -38)], size=2.4) + [EMBERS((0, 8, -14), 240, 0.16)],
  crowds=TOWN(10, mood="worried", walk=0.6, run=True),
  sound="hit", sfx=[ev("riser_fear", 0, -3, lead=7.15), ev("transition", 0)])

# 171: "Sparks jumped across the roofs."
S("sparks_roof", 171, "night",
  [],
  cam([0, 9.0, -16], [9.5, 6.2, 12.0], push=0.14),
  vfx=flames([(-10, 9.5, -10), (-10, 9.5, -26)], size=2.6) + [EMBERS((0, 12, -16), 340, 0.18)],
  crowds=TOWN(11, mood="panic", walk=0.75, run=True),
  sound="whoosh", sfx=[ev("whoosh_air", 0), ev("crowd_panic", 0, -2, dur="shot")])

# 176: "Orange smoke curled past the windows."
S("orange_smoke", 176, "night",
  [A("narrator", 2.0, -6, -12, "hollowShock", faces=[(180, "worried")], look=[-0.04, -0.04])],
  med(2.0, -6, side=3.0, dist=12.4, push=0.12),
  vfx=flames([(-9.5, 5.5, -12), (-9.5, 6.5, -26)], size=2.3) + [EMBERS((0, 9, -12), 220, 0.16)],
  crowds=TOWN(12, mood="panic", walk=0.7, run=True), sfx=[ev("hiss", 0, -3)])

# 182: "The town needed that warning bell."
S("need_bell", 182, "plazaN",
  [],
  cam([0, 6.2, -18.5], [5.4, 5.2, 6.5], push=0.14),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 10, -14), 260, 0.16)],
  sound="hit", sfx=[ev("riser", 0, -2, lead=1.84)])

# 188: "Bram sprinted into the square and yelled for help."
S("bram_run", 188, "plazaN",
  [A("bram", -5.2, 2.0, None, "angryTalk", faces=[(194, "scream")], clips=[("runLeaning", -1000)], to=[0, -6.5], talk=True)],
  track([-4.0, 4.2, 2.0], [2.8, 4.6, 13.0], [5.2, 0, -8.5]),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 10, -14), 220, 0.16)],
  crowds=SIDES(13, mood="panic", walk=0.55, run=True, z0=-42, z1=-16),
  sfx=[ev(next_whoosh(), 0), ev("crowd_panic", 0, -3, dur="shot")])

# 197: "First jar, gone."
S("bram_try1", 197, "plazaN",
  [A("bram", 0, -6.5, 22, "scream", faces=[(199, "worried")], clips=[("handUpQuick", 197)])],
  med(0, -6.5, side=3.4, dist=13.0, h=4.6, ty=3.8, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_WITH_JARS(0, -9.2, lit_count=2)), PUFF((0, 2.9, -9.2), 8, 2.0, "#ffe088", 0.45), EMBERS((0, 10, -14), 220, 0.16)],
  sound="hit", sfx=[ev(next_pop(), 0), ev("hiss", 2, -5)])

# 200: "The bell didn't move." (Pulled back — full bell silhouette)
S("bell_still1", 200, "plazaN",
  [],
  cam([0, 6.2, -18.8], [-5.2, 5.4, -0.5], push=0.14),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 9, -15), 220, 0.16)],
  sfx=[ev("click", 2)])

# 204: "Second jar, empty."
S("bram_try2", 204, "plazaN",
  [A("bram", 0, -6.5, 12, "scream", faces=[(206, "hollowShock")], clips=[("armsUp", 204)])],
  med(0, -6.5, side=2.4, dist=12.4, h=4.6, ty=3.9, push=0.10),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_WITH_JARS(0, -3.6, lit_count=1)), PUFF((0.8, 2.8, -3.6), 7, 1.8, "#ffd278", 0.42)],
  sound="hit", sfx=[ev(next_pop(), 0)])

# 207: "Still nothing."
S("still_nothing", 207, "plazaN",
  [A("narrator", -2.8, -5.8, 14, "worried", look=[0, -0.04]), A("bram", 2.4, -6.4, -18, "blank", talk=False)],
  cam([0, 4.1, -6], [2.2, 4.8, 10.2], push=0.10, fov=50),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 9, -14), 220, 0.16)],
  sfx=[ev("clock_tick", 0, -6, dur="shot")])

# 209: "On his third try, he screamed one clean command."
S("bram_try3", 209, "plazaN",
  [A("bram", 0, -6.5, 14, "grittedAngry", faces=[(214, "scream")], clips=[("castForward", 214)])],
  med(0, -6.5, side=-3.2, dist=12.2, push=0.12, shake=IMPACT(fr(214) - fr(209))),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), PUFF((0, 4.4, -8.5), 10, 2.4, "#ffe49c", 0.5), EMBERS((0, 10, -14), 240, 0.16)],
  sound="whoosh", sfx=[ev(next_whoosh(), 0)])

# 218: "Click. His mouth locked tight."
S("bram_locked", 218, "plazaN",
  [A("bram", 0, -6.5, 10, "hollowShock", faces=[(221, "blank")], clips=[("shrugOut", 219)])],
  med(0, -6.5, side=2.2, dist=12.0, h=4.6, ty=3.9, push=0.10, shake=IMPACT(0)),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_WITH_JARS(0, -3.6, lit_count=0))],
  sound="hit", sfx=[ev("click", 0)])

# 223: "Teacher Tessa tried her sharpest whistle."
S("tessa_try", 223, "plazaN",
  [A("tessa", 0, -6.5, 12, "angryTalk", faces=[(227, "scream")], clips=[("handUpQuick", 226)])],
  med(0, -6.5, side=3.0, dist=12.2, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 10, -14), 240, 0.16)],
  crowds=SIDES(14, mood="panic", walk=0.45, z0=-42, z1=-16),
  sound="whoosh", sfx=[ev(next_whoosh(), 0), ev(next_pop(), 5)])

# 229: "Empty."
S("tessa_empty", 229, "plazaN",
  [A("tessa", 0, -6.5, 8, "hollowShock", faces=[(229, "blank")])],
  med(0, -6.5, side=-2.2, dist=11.8, h=4.6, ty=3.9, push=0.08),
  vfx=[props(*CRATE_WITH_JARS(0, -3.6, lit_count=0))],
  sfx=[ev("click", 0)])

# 230: "The mayor poured three full jars at the rusted gate." (Uses plazaN — NO empty void!)
S("mayor_try", 230, "plazaN",
  [A("mayor", 0, -6, 12, "angryTalk", faces=[(234, "scream")], clips=[("castForward", 232)])],
  med(0, -6, side=3.2, dist=12.8, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_WITH_JARS(0, -3.6, lit_count=3)), EMBERS((0, 10, -14), 260, 0.16)],
  crowds=SIDES(15, mood="panic", walk=0.4, z0=-44, z1=-18),
  sound="whoosh", sfx=[ev("transition", 0), ev(next_pop(), 3)])

# 240: "Nothing." (Uses plazaN — town walls stay visible!)
S("mayor_fail", 240, "plazaN",
  [A("mayor", 0, -6, 8, "blank", faces=[(240, "worried")])],
  close(0, -6, side=1.4, dist=9.2, h=4.8, ty=4.6),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 9, -14), 220, 0.16)],
  sfx=[ev("click", 0)])

# 241: "Now every grownup stood trapped in silence."
S("all_silent", 241, "plazaN",
  [A("mayor", -3.8, -6.5, 10, "blank", talk=False), A("tessa", 0, -6.2, 6, "worried", talk=False), A("bram", 3.8, -6.6, -15, "hollowShock", talk=False)],
  wide(0, -6, side=5.5, dist=21, h=6.2, ty=4.4, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 10, -14), 260, 0.16)],
  crowds=TOWN(16, mood="worried", walk=0.05, z0=-46, z1=-22),
  sfx=[ev("crowd_panic", 0, -6, dur="shot")])

# 248: "Only crackling roofs and rising smoke."
S("crackling_roofs", 248, "night",
  [],
  cam([0, 7.8, -16], [-8.5, 5.0, 10.0], push=0.14),
  vfx=flames([(-10, 6.0, -10), (-10, 6.5, -24)], size=2.6) + [EMBERS((0, 12, -14), 340, 0.18)],
  sfx=[ev("fire", 0, -1, dur="shot")])

# ================================================================ ACT 4: REFRAME & CLIMAX (254-390)
# 254: "That's when I understood."
S("understood", 254, "plazaN",
  [A("narrator", 0, -5.5, 10, "blank", faces=[(256, "bigHappy")], clips=[("handUpQuick", 256)])],
  close(0, -5.5, side=1.4, dist=9.2, h=4.8, ty=4.6),
  vfx=[EMBERS((0, 10, -14), 200, 0.16)],
  sound="hit", sfx=[ev("bell_pop", 1)])

# 258: "Neat words aren't the only thing a jar can hold."
S("reframe_line", 258, "kitchenL",
  [A("grandma", 2.0, -5.6, -10, "dotSmile", faces=[(263, "happyArcs")])],
  cam([0.6, 4.0, -5.2], [-2.2, 4.8, 8.6], push=0.10, fov=50),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*JAR(-1.0, 2.49, -3.2, lit=True))],
  sfx=[ev("transition", 0), ev("riser", 0, -3, lead=1.84)])

# 268: "The bell wasn't listening for a speech." (Pulled back — full bell silhouette)
S("bell_not_speech", 268, "plazaN",
  [],
  cam([0, 6.2, -18.8], [5.2, 5.2, -0.5], push=0.14),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), EMBERS((0, 9, -15), 220, 0.16)],
  sfx=[ev("loading_soft", 0, -5, dur="shot")])

# 275: "It was jammed shut with years of rust."
S("jammed_rust", 275, "plazaN",
  [],
  cam([0, 5.8, -18.8], [-4.8, 5.0, -1.5], push=0.14),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), RUST_POUR((0, 4.4, -16.2))],
  sound="hit", sfx=[ev("hiss", 0, -5)])

# 283: "It needed something ugly enough to shake it loose."
S("something_ugly", 283, "plazaN",
  [A("narrator", 0, -5.5, 10, "smug", faces=[(288, "grittedAngry")], clips=[("shrugOut", 285)])],
  close(0, -5.5, side=-1.5, dist=9.2, h=4.8, ty=4.6),
  vfx=[EMBERS((0, 10, -14), 220, 0.16)],
  sfx=[ev(next_pop(), 2)])

# 292: "I grabbed my last cracked jar off the kitchen shelf."
S("grab_jar", 292, "kitchenL",
  [A("narrator", -2.0, -5.6, 14, "bigHappy", faces=[(298, "grittedAngry")], clips=[("reachForward", 293)])],
  cam([-1.4, 3.9, -4.8], [2.4, 4.8, 8.6], push=0.10, fov=50),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*JAR(-1.0, 2.49, -3.2, lit=True))],
  sfx=[ev("transition", 0), ev(next_pop(), 1)])

# 302: "Ran down the burning street."
S("run_street", 302, "night",
  [A("narrator", 1.8, -18.0, None, "grittedAngry", faces=[(305, "angryTalk")], clips=[("runLeaning", -1000)], to=[1.8, -5.0], talk=True)],
  track([1.8, 4.2, -18.0], [5.8, 4.6, -5.0], [0, 0, 13.0]),
  vfx=flames([(-9.5, 2.2, -8), (-9.5, 2.2, -24)], size=2.4) + [EMBERS((0, 9, -12), 280, 0.16)],
  crowds=SIDES(17, mood="panic", walk=0.6, run=True, z0=-46, z1=-16),
  sound="whoosh", sfx=[ev(next_whoosh(), 0)])

# 307: "Pressed the rim straight against the brass." (Front-3/4 angle so arm stays visibly attached!)
S("press_rim", 307, "plazaN",
  [A("narrator", -2.2, -12.5, 38, "grittedAngry", clips=[("reachForward", 307)])],
  cam([0, 5.2, -16.2], [5.8, 5.0, -3.5], push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_ONE_JAR(-1.0, -13.5, lit=True))],
  sound="hit", sfx=[ev("click", 2)])

# 314: "First hum. Just a squeak."
S("hum_1", 314, "plazaN",
  [A("narrator", -2.2, -12.5, 30, "worried", faces=[(317, "disgust")])],
  cam([0, 5.0, -15.8], [-5.2, 4.8, -2.5], push=0.10),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_ONE_JAR(-1.0, -13.5, lit=True)), PUFF((-1.0, 2.9, -13.5), 5, 1.5, "#ffe296", 0.4)],
  sfx=[ev(next_pop(), 0), ev("hiss", 2, -6)])

# 319: "Second hum, deeper. Buzz, buzz, buzz."
S("hum_2", 319, "plazaN",
  [A("narrator", -2.2, -12.5, 34, "grittedAngry", faces=[(322, "scream")], clips=[("handUpQuick", 322)])],
  cam([0, 5.4, -16.4], [5.6, 5.0, -2.2], push=0.12, shake=RUMBLE(fr(322) - fr(319), 26)),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True)), props(*CRATE_ONE_JAR(-1.0, -13.5, lit=True)), RUST_POUR((0, 4.2, -16.2))],
  sound="hit", sfx=[ev("riser_burst", 0, -1, lead=2.31)])

# 325: "The wall shivered." (Subtle bell tilt, pulled back so full bell + frame visible)
S("wall_shiver", 325, "plazaN",
  [],
  cam([0, 6.2, -18.8], [-5.6, 5.2, -0.2], push=0.12, shake=RUMBLE(0, 22)),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True, tilt=2)), RUST_POUR((0, 4.4, -16.2)), EMBERS((0, 10, -15), 240, 0.16)],
  sfx=[ev("hiss", 0, -3)])

# 328: "I tilted my head back and poured every crooked note I had into that jar."
S("pour_all", 328, "plazaN",
  [A("narrator", -2.2, -12.5, 28, "scream", faces=[(336, "grittedAngry")], clips=[("handUpQuick", 334)])],
  cam([0, 5.2, -15.8], [5.6, 4.8, -1.8], push=0.12, shake=RUMBLE(fr(334) - fr(328), 28)),
  vfx=[props(*BELL(0, 2.2, -19, rusty=True, tilt=-2)), props(*CRATE_ONE_JAR(-1.0, -13.5, lit=True)), PUFF((-1.0, 3.0, -13.5), 10, 2.2, "#ffe488", 0.5)],
  sound="whoosh", sfx=[ev("loading_anim", 0, -4, dur="shot")])

# 343: "Crack! Red rust poured off the rim like sand." (Clean unrusted bell, full frame)
S("crack_rust", 343, "plazaN",
  [],
  cam([0, 6.2, -18.8], [5.2, 5.2, 0.0], push=0.12, shake=IMPACT(0)),
  vfx=[props(*BELL(0, 2.2, -19, rusty=False, tilt=3)), RUST_POUR((0, 4.2, -16.2)), RUST_POUR((-1.8, 3.6, -16.0))],
  sound="hit", sfx=[ev("thunder", 0, 2), ev("hiss", 2, -2)])

# 352: "The giant bell swung wide and boomed across the town."
S("bell_boom", 352, "plazaN",
  [A("narrator", -2.6, -10.5, 20, "bigHappy", clips=[("armsUp", 356)], talk=False)],
  cam([0, 6.0, -17.5], [-5.8, 5.2, 1.5], push=0.12, shake=RUMBLE(fr(358) - fr(352), 30)),
  vfx=[props(*BELL(0, 2.2, -19, rusty=False, tilt=-4)), PUFF((0, 4.5, -16.0), 10, 2.8, "#ffe49c", 0.5), EMBERS((0, 12, -14), 300, 0.18)],
  sound="hit", sfx=[ev("bell_pop", 0, 2), ev("thunder", 4, 1)])

# 362: "Doors banged open."
S("doors_open", 362, "night",
  [A("kid", -2.8, -8, 22, "bigHappy", clips=[("armsUp", 363)]), A("grandma", 2.6, -9, -22, "happyArcs", talk=False)],
  med(0, -8, side=3.4, dist=13.2, push=0.12),
  vfx=flames([(-9.5, 2.2, -6)], size=2.2) + [EMBERS((0, 9, -12), 220, 0.16)],
  crowds=TOWN(18, mood="happy", walk=0.5, run=True),
  sound="whoosh", sfx=[ev(next_whoosh(), 0), ev(next_pop(), 2)])

# 365: "Neighbors ran out with buckets and saved every roof on the block." (No unexplained gray cylinders!)
S("save_roofs", 365, "night",
  [A("mayor", -3.0, -8, 18, "bigHappy", clips=[("runLeaning", -1000)], to=[-3.0, -2.5], talk=False), A("tessa", 2.6, -9, -18, "happyArcs", clips=[("cheerLoop", 371)], talk=False)],
  wide(0, -8, side=5.8, dist=20.0, h=6.4, ty=4.4, push=0.12),
  vfx=[PUFF((-6, 6.0, -10), 10, 3.2, "#dce6f2", 0.45)],
  crowds=TOWN(19, mood="happy", cheer=0.6, walk=0.45),
  sfx=[ev("crowd_cheer", 0, -2, dur="shot"), ev("splash", 4, -4)])

# 377: "The whole square stood in the embers, staring at me."
S("square_stare", 377, "plazaN",
  [A("narrator", 0, -4.5, 10, "blank", faces=[(384, "dotSmile")]), A("mayor", -4.8, -8.5, 28, "blank", talk=False), A("tessa", 4.6, -8.2, -28, "happyArcs", talk=False)],
  wide(0, -6, side=5.5, dist=21.0, h=6.2, ty=4.5, push=0.12),
  vfx=[props(*BELL(0, 2.2, -19, rusty=False)), EMBERS((0, 9, -14), 180, 0.14)],
  crowds=TOWN(20, mood="calm", walk=0.05, z0=-46, z1=-22),
  sfx=[ev("transition", 0)])

# 387: "Nobody said a word."
S("nobody_word", 387, "plazaN",
  [A("narrator", 0, -4.5, 8, "deadpan", faces=[(389, "happyArcs")])],
  close(0, -4.5, side=1.4, dist=9.2, h=4.8, ty=4.6),
  vfx=[EMBERS((0, 9, -14), 160, 0.14)],
  sfx=[ev("camera_shutter", 2, -4)])

# ================================================================ ACT 5: CHALKBOARD & CODA (391-434)
# Keep 391–404 in `plazaN` (consistent night lighting — NO abrupt jump to daylight!)
# 391: "Then Bram stepped forward holding a tiny chalk board."
S("bram_step", 391, "plazaN",
  [A("bram", 3.0, -9.5, None, "dotSmile", faces=[(396, "bigHappy")], clips=[("walk", -1000)], to=[0.8, -5.0], talk=True), A("narrator", -2.8, -5.0, 26, "neutralTalk", talk=False)],
  cam([0.4, 4.1, -6.2], [3.2, 4.8, 10.6], push=0.10, fov=50),
  vfx=[props(*BELL(0, 2.2, -19, rusty=False)), props(*CHALKBOARD_STAND(3.6, -4.8)), EMBERS((0, 9, -14), 140, 0.14)],
  crowds=TOWN(21, mood="happy", walk=0.1, z0=-46, z1=-22),
  sfx=[ev("transition", 0), ev(next_pop(), 4)])

# 400: "He wrote one word. \"Nice.\"" (Chalkboard sits beside Bram on a grounded stand, never blocking his face!)
S("nice_word", 400, "plazaN",
  [A("bram", 0.6, -5.0, 12, "bigHappy", faces=[(404, "happyArcs")], clips=[("handUpQuick", 400)])],
  cam([1.6, 4.0, -4.9], [2.4, 4.6, 8.2], push=0.06, fov=50),
  vfx=[props(*CHALKBOARD_STAND(3.4, -4.8)), EMBERS((0, 9, -14), 120, 0.14)],
  sound="hit", sfx=[ev("bell_pop", 4), ev("camera_shutter", 4, -5)])

# 405: "Now nobody laughs when my voice rattles the spoons at breakfast." (Morning — next day!)
S("coda_kitchen", 405, "kitchenL",
  [A("narrator", -2.0, -5.6, 12, "bigHappy", faces=[(411, "laugh")], clips=[("handUpQuick", 411)]), A("grandma", 2.0, -5.6, -14, "laugh", talk=False)],
  cam([0, 4.0, -5.6], [1.2, 4.8, 9.6], push=0.08, fov=52),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(0, 2.49, -3.2, lit_count=3))],
  sfx=[ev("transition", 0), ev("crowd_cheer", 0, -7, dur="shot")])

# 416: "And Bram still guards the gate every morning." (Daytime — torches OFF!)
S("coda_gate", 416, "streetL",
  [A("bram", 0, -6, 12, "smug", faces=[(421, "happyArcs")], clips=[("wave", 418)])],
  med(0, -6, side=3.0, dist=12.4, push=0.12),
  vfx=[props(*BELL(0, 2.2, -22, rusty=False))],
  crowds=TOWN(22, mood="happy", walk=0.35),
  sfx=[ev("transition", 0), ev(next_pop(), 2)])

# 424: "Only now, he keeps a cracked spare jar on his belt."
S("coda_final", 424, "streetL",
  [A("bram", 0, -6, 8, "bigHappy", faces=[(431, "smug")], clips=[("shrugOut", 429)])],
  med(0, -6, side=2.2, dist=12.2, h=4.6, ty=3.8, push=0.10),
  vfx=[props(*CRATE_ONE_JAR(0, -3.6, lit=True))],
  crowds=TOWN(22, mood="happy", walk=0.3),
  sound="hit", sfx=[ev("bell_pop", 6)])

# ---------------------------------------------------------------- write story.json
out = {
    "title": "Voices Stay In Jars",
    "audio": "audio/voices-in-jars.wav",
    "names": ["Bram", "Tessa", "Grandma", "Buzz-Jar"],
    "fps": 30,
    "width": 1080,
    "height": 1920,
    "shots": shots,
}
dst = os.path.join(HERE, "story.json")
with open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {dst} ({len(shots)} shots)")
