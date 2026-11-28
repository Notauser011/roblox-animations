"""Writes story.json for 'The Puddles Show Tomorrow'. Shots are listed in order with the word index they start on.
usage: python projects/puddle-boy/make_story.py   (run from the studio folder)"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[i]["t"] * 30)
shots = []

# ---------------------------------------------------------------- helpers
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z]}
    if yaw is not None: a["yaw"] = yaw
    a["faces"] = [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]
    if clips:
        a["clips"] = [({"clip": c, "word": w} if isinstance(w, int) and w >= 0 else {"clip": c, "at": -w - 1000}) for c, w in clips]
    a.update(kw); return a

TALKERS = {"neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried", "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "eyesClosedTalk"}
PAIR = {"neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs", "dotSmile": "happyArcs", "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown", "hollowShock": "blank", "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan"}
HELD = lambda clip: (clip, -990)

def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, rise=0, pan=None, to=None, out=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.08) if near else push) for i in range(3)]
    p1[1] += rise
    keys = []
    if whip: keys += [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}]
    else: keys += [{"u": 0, "pos": p0, "target": t}]
    t1 = pan if pan else t
    if out:
        keys += [{"u": 0.9, "pos": p1, "target": t1, "ease": "linear"}, {"u": 1.07, "pos": p1, "target": [t1[0] + out, t1[1], t1[2]], "ease": "easeInQuart"}]
    else: keys += [{"u": 1, "pos": p1, "target": t1, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c

def med(x, z, side=3.0, dist=11.5, h=4.4, ty=3.9, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c

IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
DREAD = lambda f=0: [{"f0": f, "f1": f + 25, "ampDeg": [0.25, 0.35], "mode": "random"}]

CUE = [0]; NIGHT = [False]
def cloud(x, z, kind="pillow", appear=None, pour=None, vanish=None, **kw):
    base = {"pillow": dict(pos=[x, 7.3, z], size=3.0, dark=0.3), "barn": dict(pos=[x, 11.5, z - 1], size=15, dark=0.5, rain=0.6), "mid": dict(pos=[x, 9.5, z], size=7, dark=0.45)}[kind]
    v = {"type": "cloud", **base, **kw}
    if NIGHT[0]: v.setdefault("glow", 0.22)
    for k, w in (("appear", appear), ("pour", pour), ("vanish", vanish)):
        if w is not None: v[k] = fr(w) - fr(CUE[0])
    return v

RAIN = lambda c=(0, 13, -4), n=2600: {"type": "rain", "count": n, "box": [44, 30, 34], "centre": list(c)}
EMBERS = lambda c=(0, 12, -14), n=320, size=0.16: {"type": "embers", "count": n, "box": [60, 30, 60], "centre": list(c), "size": size}
STEAM = lambda pos, n=14, size=7, color="#e6e2de", op=0.35: {"type": "steam", "pos": list(pos), "count": n, "spread": 8, "rise": 9, "size": size, "color": color, "opacity": op}
def props(*items): return {"type": "props", "items": [dict(i) for i in items]}
def WATER(x, z, w=7, l=7, **kw): return {"type": "water", "pos": [x, 0.04, z], "size": [w, l], **kw}
def crowd(area, n, pal="water", facing=0, cheer=0.0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}
def TOWN(seed=1, cheer=0.0, z0=-70, z1=-14, mood="calm", walk=0.4, run=False):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [crowd([-8, z0, 12, z1], 34, "water", 0, cheer, seed, **w), crowd([-8, z0, 12, z1], 26, "fire", 0, cheer, seed + 7, **w),
            crowd([-8, z0 - 70, 14, z0 - 4], 26, "water", 0, cheer, seed + 3, **w), crowd([7, z1 + 1, 13, z1 + 9], 5, "fire", -40, cheer, seed + 5, mood=mood)]
def SIDES(seed=1, mood="calm", walk=0.5, run=False, z0=-80, z1=-4):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [crowd([-8, z0, -2.5, z1], 22, "water", 60, 0, seed, **w), crowd([6.5, z0, 13, z1], 22, "fire", -60, 0, seed + 4, **w)]

FOG = {"sky": {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}, "fog": {"color": "#cfdcf2", "density": 0.0026}, "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95}, "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}}}
STORM_FOG = {"sky": {"top": "#1a2a3a", "horizon": "#2a3a4a", "gradientHeight": 0.5, "haze": "#3a4a5a", "hazeHeight": 0.06, "cloudLight": "#4a5a6a", "cloudDark": "#1a2a3a", "cloudCover": 0.85, "cloudScale": 1.5, "cloudSeed": 12}, "fog": {"color": "#2a3a4a", "density": 0.006}, "lights": {"hemi": {"sky": "#3a4a5a", "ground": "#1a2a3a", "intensity": 0.6}, "key": {"color": "#8aa0b0", "intensity": 1.8, "from": [0.55, 0.62, 0.6], "shadow": True}}}
LATE_POST = {"toneMapping": "none", "exposure": 0.8, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 0.99, 0.94], "gamma": 1, "vignette": 0}}
LATE_IN = {"lights": {"hemi": {"sky": "#e6cfb8", "ground": "#8a6a54", "intensity": 1.45}, "key": {"color": "#ffe2c4", "intensity": 1.7, "from": [0.5, 0.6, 0.7], "shadow": True}}, "post": LATE_POST}
KITCH_L = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.55}, "key": {"color": "#ffe6c0", "intensity": 2.5, "from": [-0.55, 0.6, 0.6], "shadow": True}}}
SIGN_AWAY = {"sign": {"x": -9.55, "y": -80, "z": -18, "w": 4, "h": 7, "panel": "#786a92", "trim": "#847690", "glyph": "#8f8068", "yaw": 0}}
# Shadow focus per shot will be set dynamically based on main actor position.
# Base scenes no longer include a fixed shadow.focus.
SCENES = {
    "street":  dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=FOG),
    "kitchen": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L),
}

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sound=None, dress=True, **over):
    vfx = list(vfx) + ([props(*DRESS[scene])] if scene in DRESS and dress else [])
    NIGHT[0] = (scene == "kitchen")
    # Shadow focus: use first actor's position (x, 0, z) so the key light hits them
    main = actors[0] if actors else {"pos": [0, 0]}
    shadow_focus = [main["pos"][0], 0, main["pos"][1]]
    shadow_extent = 44 if scene == "street" else 26
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera, "shadow": {"focus": shadow_focus, "extent": shadow_extent}}
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    if sound: s["sound"] = sound
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(s.get(k), dict): s[k] = {**s[k], **v}
        else: s[k] = v
    shots.append(s)

STREET_DRESS = [
    dict(shape="box", pos=[-7.8, 0.7, -9], size=[1.4, 1.4, 1.4], color="#8a6a48", rotY=20),
    dict(shape="box", pos=[-7.6, 1.9, -9.1], size=[1.0, 1.0, 1.0], color="#9a7a54", rotY=-15),
    dict(shape="box", pos=[-6.6, 1.3, -24], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=8),
    dict(shape="box", pos=[7.5, 1.3, -32], size=[4.2, 2.6, 2.2], color="#7a5a3c", rotY=-10),
    dict(shape="box", pos=[-8.4, 0.9, -3], size=[0.75, 1.8, 0.65], color="#6a4a30"),
    dict(shape="box", pos=[9.0, 0.9, -15], size=[0.75, 1.8, 0.65], color="#6a4a30"),
]
STREET_PROPS = [
    dict(shape="cylinder", pos=[0, 1.2, -15], size=[0.3, 3], color="#8a6a48", rotY=0),
    dict(shape="cylinder", pos=[0, 1.2, 15], size=[0.3, 3], color="#8a6a48", rotY=180),
    dict(shape="cylinder", pos=[-10, 0.5, -20], size=[0.5, 0.5, 2], color="#7a5a3c"),
    dict(shape="cylinder", pos=[10, 0.5, 20], size=[0.5, 0.5, 2], color="#7a5a3c"),
    dict(shape="cylinder", pos=[-5, 0.5, 0], size=[0.6, 0.6, 1.5], color="#9a7a54"),
    dict(shape="cylinder", pos=[5, 0.5, 0], size=[0.6, 0.6, 1.5], color="#9a7a54"),
]
DRESS = {"street": STREET_DRESS + STREET_PROPS, "kitchen": []}

# 1. Opening: "In this world, every puddle shows you tomorrow."
# Camera starts on a puddle at z=0; dryfoot stands nearby at z=10, looking at it.
S("world", 0, "street", [
    A("dryfoot", 0, 10, 0, "neutralTalk", look=[0, -0.05]),  # looking down at puddle
], cam([0, 4.5, 8], [0, 4.5, 0], push=0.35), vfx=[cloud(0, -6, kind="barn"), WATER(0, 0, w=4, l=4, deep="#2a3a4a", light="#4a6a7a", line="#6a8a9a", lineAmount=0.4)], crowds=TOWN(1), sound="whoosh")

# 2. "Not the sky. Tomorrow."
S("sky", 8, "street", [
    A("dryfoot", 0, 10, 0, "smug", faces=[(10, "happyArcs")], look=[0, -0.05]),
], med(0, -6, side=2.5, push=0.4), vfx=[cloud(0, -6, kind="barn")], crowds=TOWN(1))

# 3. "You see, kids check the puddles before school."
S("check", 12, "street", [
    A("bram", -4, -4, 0, "bigHappy", faces=[(14, "happyArcs")], clips=[("handUpQuick", 14)]),
    A("tallkid", 3, -4, 0, "happyArcs"),
    A("baker", -3, -2, 0, "happyArcs"),
], wide(0, -12, side=7, dist=32, h=8, ty=5, push=0.45), vfx=[cloud(0, -6, kind="barn")], crowds=TOWN(2))

# 4. "A boy sees a haircut."
S("hair", 20, "street", [
    A("tallkid", 2, -4, 0, "neutralTalk", faces=[(24, "bigHappy")], look=[0, -0.05]),
], med(2, -4, push=0.4), vfx=[props(dict(shape="cyl", pos=[1.5, 0.5, -28], size=[0.55, 1.0, 0.4], color="#8a6a4a"))])

# 5. "A girl sees a spelling test."
S("test", 25, "street", [
    A("bram", -3, -2, 0, "neutralTalk", faces=[(30, "worried")], clips=[("shrugOut", 30)]),
], close(-3, -2, dist=8, push=0.35), vfx=[cloud(-3, -6, appear=30)])

# 6. "The baker sees a burnt loaf and stays in bed."
S("bed", 31, "street", [
    A("baker", -4, -2, 0, "neutralTalk", faces=[(38, "worried")], clips=[("shrugOut", 38)]),
], med(-4, -2, push=0.4), vfx=[props(dict(shape="box", pos=[-3.5, 2.75, -0.2], size=[0.9, 0.3, 0.9], color="#b89a5a"))])

# 7. "And there's only one rule."
S("rule", 41, "street", [
    A("dryfoot", 0, 0, 0, "angryTalk", faces=[(45, "neutralTalk")]),
], med(0, -6, push=0.45), crowds=TOWN(2))

# 8. "You can look, but you can't change what you see."
S("look", 46, "street", [
    A("dryfoot", 0, 0, 0, "neutralTalk", faces=[(55, "worried")], look=[0.03, 0]),
], close(0, 0, dist=8, push=0.35))

# 9. "But here's the weird part."
S("weird", 56, "street", [
    A("dryfoot", 0, 0, 0, "smug", faces=[(60, "neutralTalk")], clips=[("shrugOut", 58)]),
], cam([0, 4.5, 9], [0, 4.5, 14], push=0.4, whip=8), vfx=[cloud(0, -6, kind="barn")], sound="whoosh")

# 10. "My puddles are empty. Just grey sky and my own boots."
S("empty", 61, "street", [
    A("dryfoot", 0, 0, 0, "worried", faces=[(71, "blank")], look=[0, -0.05]),
], close(0, 0, dist=8, push=0.35), vfx=[WATER(0, -6, w=6, l=6, deep="#3a3a4a", light="#4a4a5a", line="#5a5a6a", lineAmount=0.3)])

# 11. "I always wear boots, even in summer."
S("boots", 72, "street", [
    A("dryfoot", 0, 0, 0, "neutralTalk", faces=[(78, "happyArcs")]),
], med(0, -6, side=-3, push=0.4))

# 12. "I hold my breath past the fountain."
S("fountain", 79, "street", [
    A("dryfoot", 0, -6, 0, "worried", faces=[(85, "blank")], look=[0, -0.05]),
], med(0, -6, push=0.35), vfx=[WATER(0, -12, w=8, l=8, deep="#2a4a5a", light="#4a7a8a", line="#7ac0d0", lineAmount=0.4, foam=0.2)])

# 13. "I know every dry stone in this town."
S("stones", 86, "street", [
    A("dryfoot", 0, 0, 0, "neutralTalk", faces=[(93, "dotSmile")], look=[0.03, 0]),
], wide(0, -12, side=6, dist=30, h=7, ty=4.5, push=0.4), crowds=TOWN(3, walk=0.5))

# 14. "The kids call me Dry Foot."
S("name", 94, "street", [
    A("bram", -3, -4, 0, "bigHappy", faces=[(99, "laugh")], clips=[("handUpQuick", 98)]),
    A("tallkid", 3, -4, 0, "laugh"),
], med(0, -4, push=0.4), crowds=TOWN(2))

# 15. "They say I don't have a tomorrow."
S("notom", 100, "street", [
    A("bram", -3, -4, 0, "smug", faces=[(106, "neutralTalk")]),
], close(-3, -4, dist=8, push=0.35))

# 16. "Bram says he's going to be captain of the guard."
S("bramcap", 107, "street", [
    A("bram", 2, -6, 0, "bigHappy", faces=[(119, "smug")], clips=[("pointUp", 113)]),
], med(2, -6, side=2.5, push=0.4), crowds=TOWN(2))

# 17. "He's seen it. Everyone has seen something."
S("seen", 117, "street", [
    A("bram", 2, -6, 0, "smug", faces=[(123, "neutralTalk")]),
    A("tallkid", -2, -4, 0, "happyArcs"),
], med(0, -5, push=0.35), crowds=TOWN(2))

# 18. "Dad always says one thing."
S("dad1", 124, "kitchen", [
    A("dad", -4, -6, 12, "dotSmile", faces=[(128, "neutralTalk")], look=[0, -0.05]),
], med(-4, -6, push=0.4), vfx=[props(*[dict(shape="box", pos=[-4, 2.75, -4.2], size=[2.2, 0.3, 1.6], color="#a87a48")])])

# 19. "\"The best days are the ones you don't see coming.\""
S("dad2", 129, "kitchen", [
    A("dad", -4, -6, 12, "dotSmile", faces=[(138, "happyArcs")], look=[0.03, 0]),
], close(-4, -6, dist=7.5, push=0.35))

# 20. "Then came the storm. Three days of rain."
S("storm", 139, "street", [
    A("dryfoot", 0, 0, 0, "worried", faces=[(146, "hollowShock")], look=[0, -0.05]),
], cam([0, 10, 30], [0, 10, 25], push=0.35, shake=IMPACT(0)), vfx=[RAIN(), cloud(0, -6, kind="barn", pour=143)], crowds=TOWN(4, mood="worried", walk=0.3), sound="hit", lookOverrides=STORM_FOG)

# 21. "The street turned into one long puddle."
S("flood", 147, "street", [
    A("dryfoot", 0, -6, 0, "hollowShock", faces=[(153, "blank")], look=[0, -0.05]),
], wide(0, -12, side=8, dist=35, h=9, ty=5, push=0.45), vfx=[WATER(0, -12, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5, foam=0.3), RAIN()], crowds=TOWN(4, mood="worried", walk=0.2), lookOverrides=STORM_FOG)

# 22. "And the whole town looked in."
S("lookin", 154, "street", [
    A("bram", -4, -4, 0, "worried", faces=[(159, "hollowShock")], look=[0, -0.05]),
    A("tallkid", 3, -4, 0, "worried", look=[0, -0.05]),
    A("baker", -2, -2, 0, "worried", look=[0, -0.05]),
], med(0, -4, push=0.35), vfx=[WATER(0, -6, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN()], crowds=TOWN(5, mood="worried", walk=0.2), lookOverrides=STORM_FOG)

# 23. "They all saw the same thing. The town underwater, everyone gone."
S("under", 160, "street", [
    A("bram", -4, -4, 0, "hollowShock", faces=[(170, "scream")]),
    A("tallkid", 3, -4, 0, "scream"),
], cam([0, 5.2, 15], [0, 5.2, 10], push=0.4, shake=IMPACT(0)), vfx=[WATER(0, -6, w=20, l=80, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.6), RAIN()], crowds=TOWN(5, mood="panic", walk=0.4), sound="hit", lookOverrides=STORM_FOG)

# 24. "So they packed their bags and ran."
S("run", 171, "street", [
    A("bram", -4, -4, None, "scream", clips=[("runLeaning", -1000)], to=[5, -4]),
    A("tallkid", 3, -4, None, "scream", clips=[("runLeaning", -1000)], to=[8, -4]),
    A("baker", -2, -2, None, "scream", clips=[("runLeaning", -1000)], to=[2, -2]),
], track([0, 3.9, -4], [-3, 4.2, 8], [15, 0, 0]), vfx=[WATER(0, -6, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN(), EMBERS()], crowds=[crowd([-8, -80, 12, -12], 30, "water", 90, 0, 1, mood="panic", walk=0.9, walkDir=0, bothWays=True, run=True), crowd([-8, -80, 12, -12], 22, "fire", 90, 0, 2, mood="panic", walk=0.9, walkDir=0, bothWays=True, run=True)], lookOverrides=STORM_FOG)

# 25. "Bram tried to jump it."
S("jump", 178, "street", [
    A("bram", 5, -4, 0, "scream", faces=[(182, "hollowShock")], clips=[("armsUp", 180)]),
], cam([5, 4.5, 8], [5, 3.8, 5], push=0.4, shake=IMPACT(fr(182)-fr(178))), vfx=[WATER(0, -6, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN()], sound="hit", lookOverrides=STORM_FOG)

# 26. "The water grabbed his boots."
S("boots2", 183, "street", [
    A("bram", 5, -4, 0, "scream", faces=[(187, "blank")]),
], close(5, -4, dist=7.5, push=0.35), vfx=[WATER(5, -4, w=4, l=4, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.7), RAIN()], lookOverrides=STORM_FOG)

# 27. "The baker tried to bail it with his oven door, and the door floated away down the street like a boat."
S("bail", 188, "street", [
    A("baker", -2, -2, 0, "scream", faces=[(202, "hollowShock")], clips=[("reachForward", 192)]),
], cam([-2, 4.5, 8], [-2, 3.8, 5], push=0.4, shake=IMPACT(fr(202)-fr(188))), vfx=[WATER(-2, -2, w=4, l=4, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN(), props(dict(shape="box", pos=[-1, 0.5, -12], size=[1.8, 0.3, 1.2], color="#7a4a2e", rotZ=5))], sound="whoosh", lookOverrides=STORM_FOG)

# 28. "The tall kid tried to block the drain with a cart. The cart sank."
S("cart", 209, "street", [
    A("tallkid", 4, -4, 0, "scream", faces=[(222, "hollowShock")], clips=[("castForward", 212)]),
], med(4, -4, push=0.4), vfx=[WATER(4, -4, w=4, l=4, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN(), props(dict(shape="box", pos=[3, 0.8, -8], size=[2.4, 1.5, 3], color="#b02a22"), dict(shape="cyl", pos=[2.5, 2.5, -8], size=[0.8, 2], color="#d8b03a"), dict(shape="cyl", pos=[3.5, 2.5, -8], size=[0.8, 2], color="#d8b03a"))], sound="hit", lookOverrides=STORM_FOG)

# 29. "And nobody could change what they saw."
S("cant", 223, "street", [
    A("dryfoot", 0, 0, 0, "grittedAngry", faces=[(229, "hollowShock")]),
], close(0, 0, dist=8, push=0.35), vfx=[WATER(0, -6, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN()])

# 30. "I looked in the puddle and saw nothing."
S("looknada", 230, "street", [
    A("dryfoot", 0, -6, 0, "worried", faces=[(237, "blank")], look=[0, -0.05]),
], close(0, -6, dist=8, push=0.35), vfx=[WATER(0, -6, w=6, l=6, deep="#3a3a4a", light="#4a4a5a", line="#5a5a6a", lineAmount=0.3), cloud(0, -6, appear=235)])

# 31. "No water, no town, nothing."
S("nada2", 238, "street", [
    A("dryfoot", 0, -6, 0, "blank", faces=[(242, "hollowShock")]),
], cam([0, 4.5, -6], [0, 4.5, -10], push=0.4), vfx=[WATER(0, -6, w=6, l=6, deep="#3a3a4a", light="#4a4a5a", line="#5a5a6a", lineAmount=0.3)])

# 32. "That's when I understood."
S("understood", 243, "street", [
    A("dryfoot", 0, -6, 0, "hollowShock", faces=[(246, "smug")]),
], close(0, -6, dist=7.5, push=0.35))

# 33. "The puddle wasn't showing me what would happen."
S("notfate", 247, "street", [
    A("dryfoot", 0, -6, 0, "smug", faces=[(254, "neutralTalk")]),
], med(0, -6, side=-3, push=0.4), vfx=[WATER(0, -6, w=6, l=6, deep="#3a3a4a", light="#4a4a5a", line="#5a5a6a", lineAmount=0.3, glint=0.2, glintGain=0.5)])

# 34. "It was showing me what I would do."
S("myplan", 255, "street", [
    A("dryfoot", 0, -6, 0, "neutralTalk", faces=[(262, "dotSmile")], look=[0.03, 0]),
], close(0, -6, dist=7.5, push=0.35))

# 35. "They had already decided to run. I hadn't decided anything."
S("decided", 263, "street", [
    A("bram", -4, -4, 0, "worried", faces=[(268, "blank")]),
    A("dryfoot", 0, -6, 0, "dotSmile", faces=[(272, "neutralTalk")]),
], med(0, -5, push=0.35), crowds=TOWN(2, mood="panic"))

# 36. "So I waded in."
S("waded", 273, "street", [
    A("dryfoot", 0, -6, None, "neutralTalk", faces=[(276, "worried")], clips=[("walk", -1000)], to=[0, -2]),
], track([0, 4.2, -6], [0, 4.2, -2], [0, 0, 4], push=0.4), vfx=[WATER(0, -6, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.5), RAIN()])

# 37. "The water came up to my knees. Then my chest."
S("knees", 277, "street", [
    A("dryfoot", 0, -2, 0, "worried", faces=[(287, "hollowShock")]),
], cam([0, 4.0, -2], [0, 2.5, 2], push=0.35), vfx=[WATER(0, -2, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.6), RAIN()])

# 38. "My boots filled up. I didn't care."
S("filled", 287, "street", [
    A("dryfoot", 0, -2, 0, "hollowShock", faces=[(293, "grittedAngry")]),
], close(0, -2, dist=7.5, push=0.35), vfx=[WATER(0, -2, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.6), RAIN()])

# 39. "My stick slipped, and I went under."
S("under2", 294, "street", [
    A("dryfoot", 0, -2, None, "scream", faces=[(300, "blank")], clips=[("armsUp", 298)], to=[0, 0]),
], cam([0, 3.5, 2], [0, 2.0, 6], push=0.4, shake=IMPACT(fr(300)-fr(294))), vfx=[WATER(0, 0, w=10, l=10, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.8), RAIN(), props(dict(shape="cyl", pos=[0.5, 0.5, 1], size=[0.2, 2], color="#4a3a2a"))], sound="hit")

# 40. "Up, up, up."
S("upup", 301, "street", [
    A("dryfoot", 0, 0, 0, "blank", faces=[(303, "hollowShock")]),
], cam([0, 3.0, 0], [0, 1.0, 4], push=0.4), vfx=[WATER(0, 0, w=10, l=10, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.9), RAIN()])

# 41. "I found the grate."
S("grate", 304, "street", [
    A("dryfoot", 0, 0, 0, "hollowShock", faces=[(307, "grittedAngry")], look=[0, -0.05]),
], cam([0, 1.2, 4], [0, 1.2, 0], push=0.35), vfx=[WATER(0, 0, w=10, l=10, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.8), RAIN(), props(*[dict(shape="box", pos=[0, 0.2, 0], size=[3, 0.4, 3], color="#3a3a3a"), dict(shape="box", pos=[-1.2, 0.6, 0], size=[0.2, 0.6, 0.2], color="#2a2a2a"), dict(shape="box", pos=[1.2, 0.6, 0], size=[0.2, 0.6, 0.2], color="#2a2a2a"), dict(shape="box", pos=[0, 0.6, -1.2], size=[0.2, 0.6, 0.2], color="#2a2a2a"), dict(shape="box", pos=[0, 0.6, 1.2], size=[0.2, 0.6, 0.2], color="#2a2a2a")])])

# 42. "I tried to lift it with my hands. Too heavy."
S("heavy", 308, "street", [
    A("dryfoot", 0, 0, 0, "grittedAngry", faces=[(317, "hollowShock")], clips=[("reachForward", 310)]),
], cam([0, 1.5, 0], [0, 1.0, 3], push=0.35), vfx=[WATER(0, 0, w=10, l=10, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.8), RAIN()])

# 43. "I hooked my stick under the bar. I pulled, and nothing moved. I pulled again."
S("pull", 318, "street", [
    A("dryfoot", 0, 0, 0, "grittedAngry", faces=[(332, "scream")], clips=[("castForward", 325), ("castForward", 330)]),
], cam([0, 1.5, 0], [0, 1.0, 3], push=0.4, shake=IMPACT(fr(326)-fr(318))), vfx=[WATER(0, 0, w=10, l=10, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.8), RAIN()])

# 44. "Glug."
S("glug", 333, "street", [
    A("dryfoot", 0, 0, 0, "scream", faces=[(334, "blank")]),
], close(0, 0, dist=7.5, push=0.35), vfx=[WATER(0, 0, w=10, l=10, deep="#0a3a4a", light="#2a6a7a", line="#5a90a0", lineAmount=0.9), RAIN()], sound="hit")

# 45. "The water spun and went down."
S("drain", 334, "street", [
    A("dryfoot", 0, 0, 0, "blank", faces=[(339, "happyArcs")], look=[0, -0.05]),
], cam([0, 2.0, 2], [0, 4.0, 8], push=0.4), vfx=[WATER(0, 0, w=10, l=10, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.6), RAIN(), cloud(0, 0, appear=337)])

# 46. "Everyone watched from the rain. Nobody said a word."
S("watch", 340, "street", [
    A("bram", -4, -2, 0, "hollowShock", faces=[(348, "worried")], look=[0.03, 0]),
    A("tallkid", 3, -2, 0, "hollowShock", look=[0.03, 0]),
    A("baker", -2, 0, 0, "hollowShock", look=[0.03, 0]),
], wide(0, -2, side=8, dist=30, h=7, ty=4.5, push=0.4), vfx=[WATER(0, -2, w=20, l=80, deep="#1a4a5a", light="#3a7a8a", line="#6ac0d0", lineAmount=0.4), RAIN()], crowds=TOWN(5, mood="stunned", walk=0.0), lookOverrides=STORM_FOG)

# 47. "Bram held out his hand. He didn't call me Dry Foot, or anything at all."
S("hand", 349, "street", [
    A("bram", -2, -2, 0, "worried", faces=[(363, "dotSmile")], clips=[("reachForward", 350)], look=[0.03, 0]),
    A("dryfoot", 0, 0, 0, "blank", faces=[(363, "bigHappy")], look=[-0.03, 0]),
], close(-2, -2, dist=8, push=0.35))

# 48. "Everyone checks the puddles again. They see themselves sweeping, painting, planting."
S("again", 364, "street", [
    A("bram", -3, -2, 0, "dotSmile", faces=[(374, "happyArcs")], look=[0, -0.05]),
    A("tallkid", 3, -2, 0, "happyArcs", faces=[(374, "bigHappy")], look=[0, -0.05]),
    A("baker", -1, 0, 0, "bigHappy", faces=[(374, "happyArcs")], look=[0, -0.05]),
], med(0, -2, push=0.4), vfx=[WATER(0, -2, w=20, l=80, deep="#2a4a5a", light="#4a7a8a", line="#7ac0d0", lineAmount=0.4, glint=0.3, glintGain=0.5), cloud(-3, -2, appear=370), cloud(3, -2, appear=371), cloud(-1, 0, appear=372)], crowds=TOWN(5, mood="calm", walk=0.4))

# 49. "Now I look in a puddle. Nothing."
S("now", 375, "street", [
    A("dryfoot", 0, -6, 0, "neutralTalk", faces=[(381, "blank")], look=[0, -0.05]),
], close(0, -6, dist=8, push=0.35), vfx=[WATER(0, -6, w=6, l=6, deep="#3a3a4a", light="#4a4a5a", line="#5a5a6a", lineAmount=0.3)])

# 50. "Dad was right. The best days are the ones you don't see coming."
S("coda", 382, "kitchen", [
    A("dad", -4, -6, 12, "dotSmile", faces=[(394, "happyArcs")], look=[0.03, 0]),
], close(-4, -6, dist=7.5, push=0.35), lookOverrides=LATE_IN)

# every face must stay alive: an actor left on one expression gets a second one half-way through the shot
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})
            if nxt - s["cue"] >= 6: a["faces"].append({"word": nxt - 1, "v": a["faces"][0]["v"]})

story = {"audio": "audio/puddle-boy.wav", "names": ["Dry Foot", "Bram", "Dad", "Baker"], "sfx": ["Glug", "Glug"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
