"""Writes story.json for 'Voices Stay In Jars'.
Shots are listed in order with the 0-based word index they start on.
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
FOG = {
    "sky": BLUE_SKY,
    "fog": {"color": "#cfdcf2", "density": 0.0028},
    "lights": {
        "hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95},
        "key": {"color": "#fff0d8", "intensity": 3.0, "from": [0.55, 0.62, 0.6], "shadow": True},
    },
    "post": {
        "toneMapping": "none",
        "exposure": 1.0,
        "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.95},
        "ao": {"radius": 1.2, "intensity": 1.0},
        "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0},
    },
}
PLAZA_DAY = {
    "sky": BLUE_SKY,
    "fog": {"color": "#cfdcf2", "density": 0.0026},
    "lights": {
        "hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 1.0},
        "key": {"color": "#fff0d8", "intensity": 2.9, "from": [0.5, 0.62, 0.62], "shadow": True},
    },
    "post": {
        "toneMapping": "none",
        "exposure": 1.0,
        "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.95},
        "ao": {"radius": 1.2, "intensity": 1.0},
        "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0},
    },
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
    "exposure": 0.85,
    "bloom": {"strength": 0.26, "radius": 0.6, "threshold": 0.95},
    "ao": {"radius": 1.2, "intensity": 1.0},
    "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 0.99, 0.93], "gamma": 1, "vignette": 0},
}
LATE = {
    "lights": {
        "hemi": {"sky": "#e8cdb8", "ground": "#8a6a58", "intensity": 0.95},
        "key": {"color": "#ffe2c0", "intensity": 2.4, "from": [0.5, 0.45, 0.7], "shadow": True},
    },
    "post": LATE_POST,
}
LATE_IN = {
    "lights": {
        "hemi": {"sky": "#e6cfb8", "ground": "#8a6a54", "intensity": 1.55},
        "key": {"color": "#ffe2c4", "intensity": 1.8, "from": [0.5, 0.6, 0.7], "shadow": True},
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
    "street": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "water": dict(set="waterStreet", setParams={}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza": dict(set="tabletPlaza", setParams=SIGN_AWAY, look="DAY_COOL", lookOverrides=PLAZA_DAY, shadow={"focus": [0, 0, -4], "extent": 32}),
    "kitchen": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "kitchenL": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=LATE_IN, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "dusk": dict(set="fireStreet", setParams={"houses": {"lit": 0.55}}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -8], "extent": 44}),
    "night": dict(set="fireStreet", setParams={"houses": {"lit": 0.8}, "flames": False}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plazaN": dict(set="tabletPlaza", setParams=SIGN_AWAY, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -6], "extent": 34}),
    "fieldN": dict(set="nightField", setParams={"houses": {"lit": 0.7}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -10], "extent": 44}),
    "streetL": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=LATE, shadow={"focus": [0, 0, -8], "extent": 44}),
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

def cam(target, frm, push=0.18, whip=None, out=None, shake=None, fov=47, rise=0, pan=None, to=None):
    t = list(target)
    p0 = list(frm)
    near = math.dist(p0, t) < 9.5  # keep close-ups gentle so heads stay in frame
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.05) if near else push * 1.25) for i in range(3)]
    p1[1] += rise
    if not to:
        p1[0] += 0.85 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = []
    if whip:
        keys += [
            {"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]},
            {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"},
        ]
    else:
        keys += [{"u": 0, "pos": p0, "target": t}]
    t1 = pan if pan else t
    if out:
        keys += [
            {"u": 0.9, "pos": p1, "target": t1, "ease": "linear"},
            {"u": 1.07, "pos": p1, "target": [t1[0] + out, t1[1], t1[2]], "ease": "easeInQuart"},
        ]
    else:
        keys += [{"u": 1, "pos": p1, "target": t1, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake:
        c["shake"] = shake
    return c

def med(x, z, side=3.0, dist=11.8, h=4.4, ty=4.0, **kw):
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

def close(x, z, side=1.5, dist=8.0, h=4.8, ty=4.7, **kw):
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

def wide(x, z, side=7, dist=28, h=8.0, ty=5.0, **kw):
    return cam([x, ty, z], [x + side, h, z + dist], **kw)

def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]
    p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake:
        c["shake"] = shake
    return c

IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.55, 0.55], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=42: [{"f0": f, "f1": f + n, "ampDeg": [0.06, 0.55], "mode": "alt", "bursts": 2}]
DREAD = lambda f=0, n=24: [{"f0": f, "f1": f + n, "ampDeg": [0.22, 0.3], "mode": "random"}]

# ---------------------------------------------------------------- props & vfx
def props(*items):
    return {"type": "props", "items": [dict(i) for i in items]}

def JAR(x, y, z, lit=True, cracked=False, scale=1.0):
    r = 0.42 * scale
    h = 0.95 * scale
    core = "#ffd258" if lit else "#2a303c"
    glow = 1.6 if lit else 0.0
    out = [
        dict(shape="cyl", pos=[x, y, z], size=[r, h], color="#c8e4f0", glow=0.12),
        dict(shape="cyl", pos=[x, y - 0.04 * scale, z], size=[r * 0.72, h * 0.68], color=core, glow=glow),
        dict(shape="cyl", pos=[x, y + h * 0.54, z], size=[r * 0.85, 0.16 * scale], color="#7a5634"),
    ]
    if cracked:
        out.append(dict(shape="box", pos=[x + r * 0.65, y + 0.05, z + r * 0.4], size=[0.08 * scale, 0.52 * scale, 0.08 * scale], color="#181c24", rotZ=28))
    return out

def THREE_JARS(x, y, z, lit_count=3, spacing=1.05, scale=1.0):
    out = []
    for k in range(3):
        out += JAR(x + (k - 1) * spacing * scale, y, z, lit=(k < lit_count), scale=scale)
    return out

def BELL(x, y, z, rusty=True, tilt=0):
    col = "#9e7c38" if not rusty else "#7c5c32"
    rust = "#8c3a22"
    it = [
        dict(shape="box", pos=[x - 5.2, y + 3.0, z], size=[1.2, 10.5, 1.2], color="#4a4038"),
        dict(shape="box", pos=[x + 5.2, y + 3.0, z], size=[1.2, 10.5, 1.2], color="#4a4038"),
        dict(shape="box", pos=[x, y + 7.6, z], size=[12.0, 1.3, 1.5], color="#3e342e"),
        dict(shape="cyl", pos=[x, y + 4.4, z], size=[2.6, 3.6], color=col, rotZ=tilt),
        dict(shape="cyl", pos=[x, y + 2.4, z], size=[3.5, 1.8], color=col, rotZ=tilt),
        dict(shape="cyl", pos=[x, y + 6.4, z], size=[1.2, 1.1], color="#4a3a2c", rotZ=tilt),
        dict(shape="cyl", pos=[x, y + 1.1, z], size=[0.6, 1.4], color="#2a2420", rotZ=tilt),
    ]
    if rusty:
        it += [
            dict(shape="box", pos=[x - 2.3, y + 2.2, z + 2.5], size=[1.3, 0.9, 0.2], color=rust),
            dict(shape="box", pos=[x + 1.9, y + 3.0, z + 2.5], size=[1.4, 0.8, 0.2], color=rust),
            dict(shape="box", pos=[x - 0.5, y + 1.7, z + 3.3], size=[1.6, 0.5, 0.2], color=rust),
        ]
    return it

def CHALKBOARD(x, y, z):
    return [
        dict(shape="box", pos=[x, y, z], size=[2.2, 1.5, 0.16], color="#20262a"),
        dict(shape="box", pos=[x, y + 0.78, z], size=[2.36, 0.14, 0.22], color="#8a623c"),
        dict(shape="box", pos=[x, y - 0.78, z], size=[2.36, 0.14, 0.22], color="#8a623c"),
        dict(shape="box", pos=[x - 0.45, y + 0.08, z + 0.11], size=[0.8, 0.14, 0.04], color="#f2f4f8", rotZ=8),
        dict(shape="box", pos=[x + 0.38, y - 0.04, z + 0.11], size=[0.65, 0.14, 0.04], color="#f2f4f8", rotZ=-4),
    ]

def BUCKET(x, y, z):
    return [
        dict(shape="cyl", pos=[x, y, z], size=[0.65, 1.05], color="#586478"),
        dict(shape="cyl", pos=[x, y + 0.48, z], size=[0.56, 0.08], color="#5aa6d8"),
    ]

def TABLE_LOW(x, z):
    return [
        dict(shape="box", pos=[x, 2.35, z], size=[7.6, 0.28, 2.6], color="#a47644"),
        dict(shape="box", pos=[x - 3.3, 1.15, z - 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x + 3.3, 1.15, z - 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x - 3.3, 1.15, z + 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x + 3.3, 1.15, z + 0.9], size=[0.32, 2.3, 0.32], color="#6f4c2c"),
        dict(shape="box", pos=[x - 1.9, 2.54, z + 0.3], size=[0.18, 0.08, 1.1], color="#cfd6de"),
        dict(shape="box", pos=[x + 1.8, 2.54, z - 0.2], size=[0.18, 0.08, 1.1], color="#cfd6de"),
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
    stall(-6.6, -24, "#c8382c", 8)
    + stall(7.5, -32, "#2f8f83", -10)
    + stall(-6.2, -52, "#e8b83a", 5)
    + barrel(-8.4, -3)
    + barrel(-7.2, -3.6)
    + barrel(9, -15)
    + banner(-8.8, -12, "#c8382c")
    + banner(-8.8, -40, "#2f8f83")
    + banner(11, -24, "#e8b83a")
)
PLAZA_DRESS = (
    stall(-11.5, -16, "#c8382c", 20)
    + stall(11.5, -18, "#2f8f83", -20)
    + barrel(-7.5, -22)
    + barrel(8.2, -23)
    + banner(-13.8, -24, "#e8b83a")
    + banner(13.8, -24, "#c8382c")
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
def flames(spots, size=2.8, light=0):
    sz = min(size, 2.9)  # cap night flame size <= 3 so it doesn't blow out
    return [{"type": "flame", "pos": list(s), "size": sz, "light": light} for s in spots] + [
        {"type": "steam", "pos": [s[0], s[1] + sz * 1.4, s[2]], "count": 6, "spread": 3, "rise": 12, "size": 5, "color": SMOKE, "opacity": 0.42}
        for s in list(spots)[:4]
    ]

EMBERS = lambda c=(0, 10, -14), n=340, size=0.18: {"type": "embers", "count": n, "box": [58, 28, 56], "centre": list(c), "size": size}
PUFF = lambda pos, n=8, size=2.6, color="#ffd878", op=0.45: {"type": "steam", "pos": list(pos), "count": n, "spread": 1.6, "rise": 5.5, "size": size, "color": color, "opacity": op}
RUST_POUR = lambda pos: {"type": "steam", "pos": list(pos), "count": 16, "spread": 3.5, "rise": -4.0, "size": 3.2, "color": "#8c3a22", "opacity": 0.6}

def crowd(area, n, pal="water", facing=0, cheer=0.0, seed=1, **kw):
    return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}

def TOWN(seed=1, cheer=0.0, z0=-68, z1=-14, mood="calm", walk=0.45, run=False):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [
        crowd([-8, z0, 12, z1], 32, "water", 0, cheer, seed, **w),
        crowd([-8, z0, 12, z1], 24, "fire", 0, cheer, seed + 7, **w),
        crowd([-8, z0 - 60, 14, z0 - 4], 22, "water", 0, cheer, seed + 3, **w),
        crowd([7, z1 + 1, 13, z1 + 9], 5, "fire", -40, cheer, seed + 5, mood=mood),
    ]

def SIDES(seed=1, mood="calm", walk=0.55, run=False, z0=-76, z1=-4):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [
        crowd([-8, z0, -2.6, z1], 20, "water", 60, 0, seed, **w),
        crowd([6.6, z0, 13, z1], 20, "fire", -60, 0, seed + 4, **w),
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
        # Ensure faces stay alive by pairing a second expression if shot has only one
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR and cue + 3 < len(W):
            a["faces"].append({"word": cue + 2, "v": PAIR[a["faces"][0]["v"]]})
    s = {
        "id": f"{len(shots) + 1:02d}_{id}",
        "cue": cue,
        **json.loads(json.dumps(SCENES[scene])),
        "actors": actors,
        "camera": camera,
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
  [A("narrator", -2.5, -8, 15, "neutralTalk"), A("bram", 2.5, -10, -20, "happyArcs"), A("kid", 6.5, -7, -30, "dotSmile")],
  wide(0, -10, side=8, dist=30, h=9.5, whip=-9, push=0.22),
  vfx=[props(*THREE_JARS(-2.5, 4.3, -6.2, 3, 0.9, 0.72))],
  crowds=TOWN(1), sound="whoosh", sfx=[ev("whoosh_air", 0)])

# 5: "three glass jars of voice each morning."
S("three_jars", 5, "street",
  [A("narrator", 0, -6, 8, "bigHappy", faces=[(9, "dotSmile")], clips=[("presentPlate", 5)])],
  med(0, -6, side=2.6, dist=11.0, push=0.20),
  vfx=[props(*THREE_JARS(0, 4.0, -3.5, 3, 1.05, 0.85))],
  crowds=TOWN(2), sfx=[ev(next_pop(), 0)])

# 12: "You see, the jars glow warm gold at sunrise."
S("jars_glow", 12, "water",
  [A("kid", -1.5, -6, 12, "happyArcs", faces=[(16, "bigHappy")]), A("tessa", 2.6, -7, -18, "dotSmile")],
  cam([0.4, 4.1, -6], [3.5, 4.5, 6.2], push=0.18),
  vfx=[props(*THREE_JARS(-1.5, 4.2, -3.6, 3, 0.95, 0.8)), PUFF((-1.5, 4.6, -3.6), 6, 1.8, "#ffe082", 0.35)],
  crowds=TOWN(3), sfx=[ev("transition", 0), ev("bell_pop", 4)])

# 21: "Talk once, and a puff leaks out."
S("puff_out", 21, "street",
  [A("narrator", 0, -6, 8, "neutralTalk", faces=[(25, "worried")], clips=[("handUpQuick", 21)])],
  close(0, -6, side=1.6, dist=8.2, h=4.8, ty=4.7),
  vfx=[props(*THREE_JARS(0.8, 3.6, -3.8, 2, 0.9, 0.72)), PUFF((0.8, 4.4, -3.8), 10, 2.2, "#ffe296", 0.55)],
  crowds=TOWN(4), sfx=[ev(next_pop(), 2), ev("hiss", 4, -6)])

# 28: "Loud kids run empty before lunch."
S("loud_kids", 28, "water",
  [A("kid", -1.2, -6, 10, "scream", faces=[(31, "blank")], clips=[("armsUp", 28)])],
  med(-1.2, -6, side=-2.8, dist=11.5, whip=7, push=0.2),
  vfx=[props(*THREE_JARS(-1.2, 4.0, -3.5, 0, 0.95, 0.78))],
  crowds=TOWN(5, mood="laugh"), sound="whoosh", sfx=[ev(next_whoosh(), 0), ev(next_pop(), 4)])

# 34: "Quiet kids save theirs for bedtime stories."
S("quiet_kids", 34, "kitchen",
  [A("narrator", -2.6, -5.5, 16, "dotSmile", faces=[(38, "happyArcs")]), A("grandma", 2.2, -5.8, -18, "dotSmile", faces=[(39, "bigHappy")])],
  cam([0, 4.1, -5.6], [1.4, 4.8, 6.2], push=0.14),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*THREE_JARS(-2.2, 3.05, -3.3, 3, 0.9, 0.72))],
  sfx=[ev("transition", 0), ev(next_pop(), 5)])

# 41: "And there's only one rule."
S("one_rule", 41, "plaza",
  [A("tessa", 0, 0, 10, "angryTalk", faces=[(44, "angryFrown")], clips=[("pointUp", 43)])],
  med(0, 0, side=2.8, dist=11.2, whip=-8, push=0.22),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True))],
  crowds=TOWN(6, z0=-46, z1=-12), sound="hit", sfx=[ev("riser", 0, -2, lead=1.84)])

# 46: "When your last jar goes dark,"
S("last_dark", 46, "plaza",
  [A("kid", 0, 0, 6, "worried", faces=[(50, "hollowShock")], look=[0, 0.04])],
  close(0, 0, side=1.4, dist=8.2, h=4.8, ty=4.7),
  vfx=[props(*THREE_JARS(0.8, 3.7, 2.2, 0, 0.85, 0.72)), props(*BELL(0, 2.0, -19, rusty=True))],
  sfx=[ev("click", 4), ev(next_pop(), 2)])

# 52: "your mouth locks shut until dawn."
S("mouth_lock", 52, "plaza",
  [A("kid", 0, 0, 6, "hollowShock", faces=[(55, "blank")], clips=[("shrugOut", 53)])],
  med(0, 0, side=-2.4, dist=10.8, push=0.18, shake=IMPACT(fr(54) - fr(52))),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True))],
  sound="hit", sfx=[ev("click", 2), ev("clock_tick", 0, -6, dur="shot")])

# 58: "But here's the weird part."
S("weird_part", 58, "plaza",
  [A("narrator", 0, 0, 12, "smug", faces=[(61, "neutralTalk")], clips=[("shrugOut", 59)])],
  med(0, 0, side=3.2, dist=11.6, whip=8, push=0.2),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True))],
  sound="whoosh", sfx=[ev(next_whoosh(), 0)])

# 63: "At the edge of town, there's a giant brass bell bolted to the stone wall."
S("giant_bell", 63, "plaza",
  [A("narrator", -4.2, -4, 150, "blank", look=[0, -0.05], talk=False)],
  cam([0, 6.2, -18], [5.5, 5.2, 6.5], push=0.22),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True))],
  sfx=[ev("riser_burst", 0, -2, lead=2.31)])

# 70: "giant brass bell bolted to the stone wall."
S("bell_detail", 70, "plaza",
  [],
  cam([0, 5.6, -18.5], [-4.5, 4.4, -7.5], push=0.25),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True))],
  sound="hit", sfx=[ev("bell_pop", 2)])

# 78: "Nobody remembers the last time it rang."
S("nobody_rem", 78, "plaza",
  [A("grandma", -2.2, -4, 20, "worried", faces=[(81, "blank")], look=[0, -0.04]), A("mayor", 2.4, -4.5, -20, "deadpan")],
  med(0, -4, side=3.0, dist=12.2, push=0.18),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True))],
  sfx=[ev("clock_tick", 0, -7, dur="shot")])

# ================================================================ ACT 2: NARRATOR, BRAM, KEEPSAKE (85-159)
# 85: "And me, I'm hopeless with my jars."
S("me_hopeless", 85, "kitchen",
  [A("narrator", -2.2, -5.5, 10, "deadpan", faces=[(88, "worried")], clips=[("shrugOut", 88)])],
  med(-2.2, -5.5, side=2.8, dist=11.0, whip=-7, push=0.2),
  vfx=[props(*TABLE_LOW(-2, -3.4)), props(*THREE_JARS(-2.0, 3.05, -3.3, 1, 0.9, 0.72))],
  sfx=[ev("transition", 0), ev(next_whoosh(), 0)])

# 92: "My voice doesn't come out smooth or neat."
S("not_smooth", 92, "kitchen",
  [A("narrator", -2.2, -5.5, 8, "worried", faces=[(97, "deadpan")])],
  close(-2.2, -5.5, side=1.5, dist=8.1, h=4.8, ty=4.7),
  vfx=[props(*TABLE_LOW(-2, -3.4))],
  sfx=[ev(next_pop(), 2)])

# 100: "It buzzes crooked and low, rattling every spoon in our kitchen."
S("rattle_spoon", 100, "kitchen",
  [A("narrator", -2.2, -5.5, 12, "bigHappy", faces=[(105, "disgust")], clips=[("handUpQuick", 101)])],
  cam([-2.0, 3.6, -4.4], [2.0, 4.4, 5.2], push=0.16, shake=IMPACT(fr(105) - fr(100))),
  vfx=[props(*TABLE_LOW(-2, -3.4)), props(*JAR(-2.0, 3.05, -3.2, lit=True, cracked=True, scale=0.85))],
  sound="hit", sfx=[ev("loading_soft", 0, -5, dur="shot")])

# 111: "Worse, I waste two jars before breakfast just humming to the floor."
S("waste_jars", 111, "kitchen",
  [A("narrator", -2.0, -5.5, 8, "deadpan", faces=[(118, "happyArcs")], look=[0, 0.05], clips=[("reachForward", 118)])],
  med(-2.0, -5.5, side=-2.8, dist=11.4, push=0.18),
  vfx=[props(*TABLE_LOW(-2, -3.4)), props(*THREE_JARS(-2.0, 3.05, -3.3, 1, 0.92, 0.78))],
  sfx=[ev(next_pop(), 3), ev("click", 7)])

# 123: "Bram has the clearest voice on our street and never spills a syllable."
S("bram_intro", 123, "street",
  [A("bram", 0, -6, 12, "smug", faces=[(129, "bigHappy")], clips=[("handUpQuick", 126)])],
  med(0, -6, side=3.0, dist=11.2, whip=8, push=0.22),
  vfx=[props(*THREE_JARS(0.8, 3.8, -3.5, 3, 0.9, 0.76))],
  crowds=TOWN(7), sound="whoosh", sfx=[ev("transition", 0), ev(next_whoosh(), 0)])

# 132: "and never spills a syllable."
S("bram_neat", 132, "street",
  [A("bram", 0, -6, 10, "smug", faces=[(134, "happyArcs")])],
  close(0, -6, side=1.4, dist=8.0, h=4.8, ty=4.7),
  vfx=[props(*THREE_JARS(0.8, 3.8, -3.5, 3, 0.9, 0.72))],
  crowds=TOWN(7), sfx=[ev(next_pop(), 2)])

# 136: "He calls me Buzz-Jar."
S("buzz_jar_1", 136, "street",
  [A("bram", 2.0, -6, -32, "laugh", faces=[(138, "smug")], clips=[("pointUp", 137)]), A("narrator", -2.2, -5.6, 30, "deadpan", faces=[(139, "worried")], talk=False)],
  cam([0, 4.1, -6], [2.4, 4.5, 6.2], push=0.16),
  crowds=TOWN(8, mood="laugh"), sound="hit", sfx=[ev(next_pop(), 3)])

# 140: "Now everyone calls me Buzz-Jar."
S("buzz_jar_all", 140, "water",
  [A("narrator", 0, -6, 10, "deadpan", faces=[(143, "blank")])],
  wide(0, -6, side=-5.5, dist=20, h=6.0, ty=4.5, push=0.2),
  crowds=TOWN(9, mood="laugh", walk=0.3), sfx=[ev("crowd_cheer", 0, -7, dur="shot")])

# 145: "Grandma always says one thing."
S("grandma_say", 145, "kitchen",
  [A("grandma", 0.4, -5.5, 10, "dotSmile", faces=[(148, "neutralTalk")], clips=[("handUpQuick", 147)])],
  med(0.4, -5.5, side=-2.6, dist=10.6, whip=-7, push=0.18),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*JAR(0.4, 3.05, -3.2, lit=True, scale=0.8))],
  sfx=[ev("transition", 0), ev(next_whoosh(), 0)])

# 150: "Neat words aren't the only thing a jar can hold."
S("keepsake_line", 150, "kitchen",
  [A("grandma", 0.4, -5.5, 8, "dotSmile", faces=[(155, "happyArcs")]), A("narrator", -3.2, -5.8, 30, "neutralTalk", faces=[(156, "dotSmile")], talk=False)],
  close(0.4, -5.5, side=1.3, dist=8.2, h=4.8, ty=4.7),
  vfx=[props(*JAR(0.4, 3.4, -3.3, lit=True, cracked=True, scale=0.82))],
  sfx=[ev("bell_pop", 2)])

# ================================================================ ACT 3: DISASTER & FAILURES (160-253)
# 160: "Then came the night the wind knocked the street torches flat."
S("turn_dusk", 160, "dusk",
  [],
  wide(0, -16, side=8, dist=30, h=9.5, push=0.25, shake=IMPACT(fr(166) - fr(160))),
  vfx=flames([(-7.6, 2.2, -4), (-7.6, 2.2, -20), (-7.6, 2.2, -36)], size=2.6) + [EMBERS((0, 8, -14), 260, 0.16)],
  crowds=TOWN(10, mood="worried", walk=0.85, run=True),
  sound="hit", sfx=[ev("riser_fear", 0, -3, lead=7.15), ev("transition", 0)])

# 171: "Sparks jumped across the roofs."
S("sparks_roof", 171, "night",
  [],
  cam([0, 9.0, -16], [9.5, 6.0, 12.0], push=0.22),
  vfx=flames([(-9, 10, -8), (-9, 10, -24), (-9, 10, -40)], size=2.8) + [EMBERS((0, 12, -16), 420, 0.2)],
  crowds=TOWN(11, mood="panic", walk=1.0, run=True),
  sound="whoosh", sfx=[ev("whoosh_air", 0), ev("crowd_panic", 0, -2, dur="shot")])

# 176: "Orange smoke curled past the windows."
S("orange_smoke", 176, "night",
  [A("narrator", 2.0, -6, -15, "hollowShock", faces=[(180, "worried")], look=[-0.04, -0.04])],
  med(2.0, -6, side=3.2, dist=11.8, push=0.2),
  vfx=flames([(-7.6, 5.5, -10), (-7.6, 6.5, -24)], size=2.5) + [EMBERS((0, 9, -12), 280, 0.18)],
  crowds=TOWN(12, mood="panic", walk=0.95, run=True), sfx=[ev("hiss", 0, -3)])

# 182: "The town needed that warning bell."
S("need_bell", 182, "plazaN",
  [],
  cam([0, 5.8, -18], [5.0, 4.5, 5.5], push=0.24),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 10, -14), 320, 0.18)],
  sound="hit", sfx=[ev("riser", 0, -2, lead=1.84)])

# 188: "Bram sprinted into the square and yelled for help."
S("bram_run", 188, "plazaN",
  [A("bram", -6.0, 2.0, None, "angryTalk", faces=[(194, "scream")], clips=[("runLeaning", -1000)], to=[0, -6.5], talk=True)],
  track([-4.5, 4.2, 2.0], [2.5, 4.6, 12.5], [6.0, 0, -8.5]),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 10, -14), 280, 0.16)],
  crowds=SIDES(13, mood="panic", walk=0.8, run=True, z0=-38, z1=-8),
  sfx=[ev(next_whoosh(), 0), ev("crowd_panic", 0, -3, dur="shot")])

# 197: "First jar, gone."
S("bram_try1", 197, "plazaN",
  [A("bram", 0, -6.5, 180, "scream", faces=[(199, "worried")], clips=[("castUpBoth", 197)])],
  med(0, -6.5, side=3.4, dist=11.6, push=0.2),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*THREE_JARS(0, 4.0, -9.0, 2, 0.9, 0.72)), PUFF((0, 4.6, -9.0), 10, 2.5, "#ffe088", 0.5), EMBERS((0, 10, -14), 260, 0.16)],
  sound="hit", sfx=[ev(next_pop(), 0), ev("hiss", 2, -5)])

# 200: "The bell didn't move."
S("bell_still1", 200, "plazaN",
  [],
  cam([0, 5.4, -18.5], [-4.2, 4.5, -7.8], push=0.22),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 9, -15), 240, 0.16)],
  sfx=[ev("click", 2)])

# 204: "Second jar, empty."
S("bram_try2", 204, "plazaN",
  [A("bram", 0, -6.5, 12, "scream", faces=[(206, "hollowShock")], clips=[("armsUp", 204)])],
  close(0, -6.5, side=1.6, dist=8.2, h=4.8, ty=4.7),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*THREE_JARS(0.8, 3.6, -4.4, 1, 0.85, 0.72)), PUFF((0.8, 4.4, -4.4), 8, 2.2, "#ffd278", 0.48)],
  sound="hit", sfx=[ev(next_pop(), 0)])

# 207: "Still nothing."
S("still_nothing", 207, "plazaN",
  [A("narrator", -3.2, -5.5, 15, "worried", look=[0, -0.04]), A("bram", 1.8, -6.5, -20, "blank", talk=False)],
  cam([0, 4.1, -6], [2.4, 4.5, 6.2], push=0.16),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 9, -14), 240, 0.16)],
  sfx=[ev("clock_tick", 0, -6, dur="shot")])

# 209: "On his third try, he screamed one clean command."
S("bram_try3", 209, "plazaN",
  [A("bram", 0, -6.5, 15, "grittedAngry", faces=[(214, "scream")], clips=[("castForward", 214)])],
  med(0, -6.5, side=-3.2, dist=11.4, push=0.22, shake=IMPACT(fr(214) - fr(209))),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), PUFF((0, 4.5, -8.5), 14, 3.0, "#ffe49c", 0.55), EMBERS((0, 10, -14), 280, 0.18)],
  sound="whoosh", sfx=[ev(next_whoosh(), 0)])

# 218: "Click. His mouth locked tight."
S("bram_locked", 218, "plazaN",
  [A("bram", 0, -6.5, 10, "hollowShock", faces=[(221, "blank")], clips=[("shrugOut", 219)])],
  close(0, -6.5, side=1.4, dist=8.1, h=4.8, ty=4.7, shake=IMPACT(0)),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*THREE_JARS(0.8, 3.6, -4.4, 0, 0.85, 0.7))],
  sound="hit", sfx=[ev("click", 0)])

# 223: "Teacher Tessa tried her sharpest whistle."
S("tessa_try", 223, "plazaN",
  [A("tessa", 0, -6.5, 12, "angryTalk", faces=[(227, "scream")], clips=[("castUpBoth", 226)])],
  med(0, -6.5, side=3.0, dist=11.4, whip=8, push=0.2),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 10, -14), 280, 0.16)],
  crowds=SIDES(14, mood="panic", walk=0.6, z0=-38, z1=-8),
  sound="whoosh", sfx=[ev(next_whoosh(), 0), ev(next_pop(), 5)])

# 229: "Empty."
S("tessa_empty", 229, "plazaN",
  [A("tessa", 0, -6.5, 8, "hollowShock", faces=[(229, "blank")])],
  close(0, -6.5, side=-1.4, dist=8.0, h=4.8, ty=4.7),
  vfx=[props(*THREE_JARS(0.8, 3.6, -4.4, 0, 0.82, 0.7))],
  sfx=[ev("click", 0)])

# 230: "The mayor poured three full jars at the rusted gate."
S("mayor_try", 230, "fieldN",
  [A("mayor", 0, -6, 12, "angryTalk", faces=[(234, "scream")], clips=[("castForward", 232)])],
  med(0, -6, side=3.2, dist=11.6, whip=-8, push=0.22),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*THREE_JARS(0, 3.8, -8.5, 3, 0.9, 0.72)), EMBERS((0, 10, -14), 320, 0.18)],
  crowds=SIDES(15, mood="panic", walk=0.5, z0=-42, z1=-10),
  sound="whoosh", sfx=[ev("transition", 0), ev(next_pop(), 3)])

# 240: "Nothing."
S("mayor_fail", 240, "fieldN",
  [A("mayor", 0, -6, 8, "blank", faces=[(240, "worried")])],
  close(0, -6, side=1.3, dist=8.0, h=4.8, ty=4.7),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 9, -14), 260, 0.16)],
  sfx=[ev("click", 0)])

# 241: "Now every grownup stood trapped in silence."
S("all_silent", 241, "plazaN",
  [A("mayor", -3.8, -6.5, 10, "blank", talk=False), A("tessa", 0, -6.2, 6, "worried", talk=False), A("bram", 3.8, -6.6, -15, "hollowShock", talk=False)],
  wide(0, -6, side=5.5, dist=20, h=6.2, ty=4.4, push=0.18),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 10, -14), 320, 0.18)],
  crowds=TOWN(16, mood="worried", walk=0.1, z0=-44, z1=-14),
  sfx=[ev("crowd_panic", 0, -6, dur="shot")])

# 248: "Only crackling roofs and rising smoke."
S("crackling_roofs", 248, "night",
  [],
  cam([0, 7.5, -16], [-8.5, 4.8, 10.0], push=0.22),
  vfx=flames([(-8.5, 6.0, -8), (-8.5, 6.5, -22), (-8.5, 6.0, -36)], size=2.8) + [EMBERS((0, 12, -14), 420, 0.2)],
  sfx=[ev("fire", 0, -1, dur="shot")])

# ================================================================ ACT 4: REFRAME & CLIMAX (254-390)
# 254: "That's when I understood."
S("understood", 254, "plazaN",
  [A("narrator", 0, -5.5, 10, "blank", faces=[(256, "bigHappy")], clips=[("handUpQuick", 256)])],
  close(0, -5.5, side=1.4, dist=8.1, h=4.8, ty=4.7),
  vfx=[EMBERS((0, 10, -14), 220, 0.16)],
  sound="hit", sfx=[ev("bell_pop", 1)])

# 258: "Neat words aren't the only thing a jar can hold."
S("reframe_line", 258, "kitchenL",
  [A("grandma", 0.4, -5.5, 10, "dotSmile", faces=[(263, "happyArcs")])],
  med(0.4, -5.5, side=-2.6, dist=10.6, push=0.18),
  vfx=[props(*JAR(0.4, 3.2, -3.3, lit=True, cracked=True, scale=0.9))],
  sfx=[ev("transition", 0), ev("riser", 0, -3, lead=1.84)])

# 268: "The bell wasn't listening for a speech."
S("bell_not_speech", 268, "plazaN",
  [],
  cam([0, 5.4, -18.5], [4.5, 4.4, -7.2], push=0.22),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), EMBERS((0, 9, -15), 240, 0.16)],
  sfx=[ev("loading_soft", 0, -5, dur="shot")])

# 275: "It was jammed shut with years of rust."
S("jammed_rust", 275, "plazaN",
  [],
  cam([0, 3.8, -18.5], [-2.5, 3.5, -10.5], push=0.25),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), RUST_POUR((0, 3.2, -16.2))],
  sound="hit", sfx=[ev("hiss", 0, -5)])

# 283: "It needed something ugly enough to shake it loose."
S("something_ugly", 283, "plazaN",
  [A("narrator", 0, -5.5, 10, "smug", faces=[(288, "grittedAngry")], clips=[("shrugOut", 285)])],
  close(0, -5.5, side=-1.5, dist=8.2, h=4.8, ty=4.7),
  vfx=[EMBERS((0, 10, -14), 240, 0.16)],
  sfx=[ev(next_pop(), 2)])

# 292: "I grabbed my last cracked jar off the kitchen shelf."
S("grab_jar", 292, "kitchenL",
  [A("narrator", -2.0, -5.5, 14, "bigHappy", faces=[(298, "grittedAngry")], clips=[("reachForward", 293)])],
  med(-2.0, -5.5, side=2.8, dist=11.0, whip=-7, push=0.2),
  vfx=[props(*JAR(-0.8, 3.8, -3.8, lit=True, cracked=True, scale=0.95))],
  sfx=[ev("transition", 0), ev(next_pop(), 1)])

# 302: "Ran down the burning street."
S("run_street", 302, "night",
  [A("narrator", 2.0, -18.0, None, "grittedAngry", faces=[(305, "angryTalk")], clips=[("runLeaning", -1000)], to=[2.0, -5.0], talk=True)],
  track([2.0, 4.2, -18.0], [5.8, 4.6, -5.5], [0, 0, 13.0]),
  vfx=flames([(-7.6, 2.2, -4), (-7.6, 2.2, -20)], size=2.6) + [EMBERS((0, 9, -12), 340, 0.18)],
  crowds=SIDES(17, mood="panic", walk=0.85, run=True, z0=-52, z1=-4),
  sound="whoosh", sfx=[ev(next_whoosh(), 0)])

# 307: "Pressed the rim straight against the brass."
S("press_rim", 307, "plazaN",
  [A("narrator", 0, -15.5, 180, "grittedAngry", clips=[("reachForward", 307)])],
  cam([0, 4.4, -17.8], [4.2, 4.2, -8.5], push=0.22),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*JAR(0, 4.0, -16.4, lit=True, cracked=True, scale=0.92))],
  sound="hit", sfx=[ev("click", 2)])

# 314: "First hum. Just a squeak."
S("hum_1", 314, "plazaN",
  [A("narrator", 0, -15.5, 180, "worried", faces=[(317, "disgust")])],
  cam([0, 4.4, -17.5], [-3.8, 4.2, -8.8], push=0.18),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*JAR(0, 4.0, -16.4, lit=True, cracked=True, scale=0.92)), PUFF((0, 4.2, -16.4), 6, 1.8, "#ffe296", 0.45)],
  sfx=[ev(next_pop(), 0), ev("hiss", 2, -6)])

# 319: "Second hum, deeper. Buzz, buzz, buzz."
S("hum_2", 319, "plazaN",
  [A("narrator", 0, -15.5, 180, "grittedAngry", faces=[(322, "scream")], clips=[("castForward", 322)])],
  cam([0, 4.6, -18.0], [4.4, 4.0, -7.8], push=0.24, shake=RUMBLE(fr(322) - fr(319), 28)),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True)), props(*JAR(0, 4.0, -16.4, lit=True, cracked=True, scale=0.95)), RUST_POUR((0, 3.0, -16.2))],
  sound="hit", sfx=[ev("riser_burst", 0, -1, lead=2.31)])

# 325: "The wall shivered."
S("wall_shiver", 325, "plazaN",
  [],
  cam([0, 5.5, -18.5], [-5.2, 4.2, -6.5], push=0.2, shake=RUMBLE(0, 24)),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True, tilt=4)), RUST_POUR((0, 3.8, -16.2)), EMBERS((0, 10, -15), 300, 0.18)],
  sfx=[ev("hiss", 0, -3)])

# 328: "I tilted my head back and poured every crooked note I had into that jar."
S("pour_all", 328, "plazaN",
  [A("narrator", 0, -15.5, 180, "scream", faces=[(336, "grittedAngry")], clips=[("castUpBoth", 334)])],
  cam([0, 4.6, -17.0], [5.0, 4.1, -6.5], push=0.24, shake=RUMBLE(fr(334) - fr(328), 32)),
  vfx=[props(*BELL(0, 2.0, -19, rusty=True, tilt=-6)), props(*JAR(0, 4.2, -16.4, lit=True, cracked=True, scale=1.0)), PUFF((0, 4.6, -16.4), 16, 3.0, "#ffe488", 0.6)],
  sound="whoosh", sfx=[ev("loading_anim", 0, -4, dur="shot")])

# 343: "Crack! Red rust poured off the rim like sand."
S("crack_rust", 343, "plazaN",
  [],
  cam([0, 4.6, -18.5], [3.6, 4.0, -8.0], push=0.24, shake=IMPACT(0)),
  vfx=[props(*BELL(0, 2.0, -19, rusty=False, tilt=12)), RUST_POUR((0, 3.5, -16.2)), RUST_POUR((-1.8, 3.0, -16.0)), RUST_POUR((1.8, 3.0, -16.0))],
  sound="hit", sfx=[ev("thunder", 0, 2), ev("hiss", 2, -2)])

# 352: "The giant bell swung wide and boomed across the town."
S("bell_boom", 352, "plazaN",
  [A("narrator", 0, -11.5, 180, "bigHappy", clips=[("armsUp", 356)], talk=False)],
  cam([0, 5.8, -18.0], [-5.5, 4.6, -2.0], push=0.22, shake=RUMBLE(fr(358) - fr(352), 36)),
  vfx=[props(*BELL(0, 2.0, -19, rusty=False, tilt=-16)), PUFF((0, 4.5, -16.0), 14, 3.5, "#ffe49c", 0.55), EMBERS((0, 12, -14), 380, 0.2)],
  sound="hit", sfx=[ev("bell_pop", 0, 2), ev("thunder", 4, 1)])

# 362: "Doors banged open."
S("doors_open", 362, "night",
  [A("kid", -3.2, -8, 40, "bigHappy", clips=[("armsUp", 363)]), A("grandma", 2.2, -9, -30, "happyArcs", talk=False)],
  med(0, -8, side=3.4, dist=12.4, whip=8, push=0.2),
  vfx=flames([(-7.6, 2.2, -4)], size=2.4) + [EMBERS((0, 9, -12), 260, 0.16)],
  crowds=TOWN(18, mood="happy", walk=0.85, run=True),
  sound="whoosh", sfx=[ev(next_whoosh(), 0), ev(next_pop(), 2)])

# 365: "Neighbors ran out with buckets and saved every roof on the block."
S("save_roofs", 365, "night",
  [A("mayor", -3.0, -8, 25, "bigHappy", clips=[("runLeaning", -1000)], to=[-3.0, -2.5], talk=False), A("tessa", 2.5, -9, -20, "happyArcs", clips=[("cheerLoop", 371)], talk=False)],
  wide(0, -8, side=6.0, dist=20.0, h=6.4, ty=4.4, push=0.2),
  vfx=[props(*BUCKET(-1.8, 0.55, -5.0)), props(*BUCKET(1.4, 0.55, -6.2)), PUFF((-6, 6.0, -10), 12, 3.6, "#dce6f2", 0.5)],
  crowds=TOWN(19, mood="happy", cheer=0.6, walk=0.7),
  sfx=[ev("crowd_cheer", 0, -2, dur="shot"), ev("splash", 4, -4)])

# 377: "The whole square stood in the embers, staring at me."
S("square_stare", 377, "plazaN",
  [A("narrator", 0, -4.5, 10, "blank", faces=[(384, "dotSmile")]), A("mayor", -4.8, -8.5, 32, "blank", talk=False), A("tessa", 4.6, -8.2, -32, "happyArcs", talk=False)],
  wide(0, -6, side=5.5, dist=21.0, h=6.2, ty=4.5, push=0.18),
  vfx=[props(*BELL(0, 2.0, -19, rusty=False)), EMBERS((0, 9, -14), 220, 0.14)],
  crowds=TOWN(20, mood="calm", walk=0.05, z0=-44, z1=-12),
  sfx=[ev("transition", 0)])

# 387: "Nobody said a word."
S("nobody_word", 387, "plazaN",
  [A("narrator", 0, -4.5, 8, "deadpan", faces=[(389, "happyArcs")])],
  close(0, -4.5, side=1.3, dist=8.1, h=4.8, ty=4.7),
  vfx=[EMBERS((0, 9, -14), 180, 0.14)],
  sfx=[ev("camera_shutter", 2, -4)])

# ================================================================ ACT 5: CHALKBOARD & CODA (391-434)
# 391: "Then Bram stepped forward holding a tiny chalk board."
S("bram_step", 391, "plazaL",
  [A("bram", 3.5, -10.0, None, "dotSmile", faces=[(396, "bigHappy")], clips=[("walk", -1000)], to=[1.5, -4.8], talk=True), A("narrator", -2.2, -4.8, 35, "neutralTalk", talk=False)],
  track([1.0, 4.1, -8.5], [4.5, 4.6, 5.2], [-1.0, 0, 3.0]),
  vfx=[props(*BELL(0, 2.0, -19, rusty=False)), props(*CHALKBOARD(1.6, 4.0, -4.0))],
  crowds=TOWN(21, mood="happy", walk=0.15, z0=-44, z1=-12),
  sfx=[ev("transition", 0), ev(next_pop(), 4)])

# 400: "He wrote one word. \"Nice.\""
S("nice_word", 400, "plazaL",
  [A("bram", 1.2, -4.8, 12, "bigHappy", faces=[(404, "happyArcs")], clips=[("presentPlate", 400)])],
  close(1.2, -4.8, side=1.4, dist=8.2, h=4.8, ty=4.7),
  vfx=[props(*CHALKBOARD(1.2, 4.0, -2.5))],
  sound="hit", sfx=[ev("bell_pop", 4), ev("camera_shutter", 4, -5)])

# 405: "Now nobody laughs when my voice rattles the spoons at breakfast."
S("coda_kitchen", 405, "kitchenL",
  [A("narrator", -2.0, -5.5, 10, "bigHappy", faces=[(411, "laugh")], clips=[("handUpQuick", 411)]), A("grandma", 2.2, -5.6, -20, "laugh", talk=False)],
  cam([0, 4.1, -5.6], [1.4, 4.8, 6.2], push=0.14),
  vfx=[props(*TABLE_LOW(0, -3.4)), props(*JAR(-2.0, 3.05, -3.2, lit=True, cracked=True, scale=0.85))],
  sfx=[ev("transition", 0), ev("crowd_cheer", 0, -7, dur="shot")])

# 416: "And Bram still guards the gate every morning."
S("coda_gate", 416, "streetL",
  [A("bram", 0, -6, 12, "smug", faces=[(421, "happyArcs")], clips=[("wave", 418)])],
  med(0, -6, side=3.0, dist=11.4, push=0.18),
  vfx=[props(*BELL(0, 2.0, -22, rusty=False))],
  crowds=TOWN(22, mood="happy", walk=0.45),
  sfx=[ev("transition", 0), ev(next_pop(), 2)])

# 424: "Only now, he keeps a cracked spare jar on his belt."
S("coda_final", 424, "streetL",
  [A("bram", 0, -6, 8, "bigHappy", faces=[(431, "smug")], clips=[("shrugOut", 429)])],
  close(0, -6, side=1.5, dist=8.2, h=4.8, ty=4.7, shake=DREAD(fr(431) - fr(424), 16)),
  vfx=[props(*JAR(0.95, 3.2, -4.3, lit=True, cracked=True, scale=0.78))],
  crowds=TOWN(22, mood="happy", walk=0.4),
  sound="hit", sfx=[ev("bell_pop", 6)])

# ---------------------------------------------------------------- write story.json
out = {
    "title": "Voices Stay In Jars",
    "fps": 30,
    "width": 1080,
    "height": 1920,
    "shots": shots,
}
dst = os.path.join(HERE, "story.json")
with open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {dst} ({len(shots)} shots)")
