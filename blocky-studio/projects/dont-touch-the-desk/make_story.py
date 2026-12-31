"""Writes story.json for 'dont-touch-the-desk' (25-second Short starring Cheese).
Usage: python projects/dont-touch-the-desk/make_story.py   (run from blocky-studio/)
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
words_path = os.path.join(HERE, "words.json")
if os.path.exists(words_path):
    W = json.load(open(words_path, encoding="utf-8"))["words"]
    def cue_word(idx):
        return min(idx, len(W) - 1)
else:
    def cue_word(idx):
        return idx

CLASSROOM_LOOK = {
    "lights": {
        "hemi": {"sky": "#eef4ff", "ground": "#a89278", "intensity": 1.8},
        "key": {"color": "#fff2d8", "intensity": 2.4, "from": [-0.6, 0.75, 0.65], "shadow": True},
    },
    "post": {
        "toneMapping": "none",
        "exposure": 1.0,
        "bloom": {"strength": 0.22, "radius": 0.55, "threshold": 0.95},
        "ao": {"radius": 1.2, "intensity": 1.0},
        "grade": {"saturation": 1.05, "contrast": 1.02, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0},
    },
}

BASE_PROPS = [
    {"prop": "wooden_table", "at": [0, -6.5], "yaw": 0},
    {"prop": "chair", "at": [0, -9.8], "yaw": 0},
    {"prop": "student_desk", "at": [-5.5, 3.5], "yaw": 0},
    {"prop": "chair", "at": [-5.5, 6.4], "yaw": 180},
    {"prop": "student_desk", "at": [5.5, 3.5], "yaw": 0},
    {"prop": "chair", "at": [5.5, 6.4], "yaw": 180},
    {"prop": "bookshelf_with_books", "at": [11.2, -5.2], "yaw": -90},
    {"prop": "potted_plant", "at": [-11.5, -9.5], "yaw": 0},
    {"prop": "door_frame", "at": [13.5, 3.5], "yaw": -90},
    {"prop": "blackboard_with_tray", "at": [0, -12.6], "y": 4.2, "yaw": 0},
    {"prop": "glass_jar_with_lid", "at": [-1.4, -6.3], "y": 2.6, "yaw": 0},
    {"prop": "golden_cheese_slice", "at": [-1.4, -6.3], "y": 2.75, "yaw": 15},
    {"prop": "stack_of_test_papers", "at": [1.6, -6.2], "y": 2.6, "yaw": -6},
]

def shot(sid, cue, actors, camera, extra_props=(), sfx=()):
    s = {
        "id": sid,
        "cue": cue_word(cue),
        "set": "kitchen",
        "setParams": {"chairs": [], "table": None},
        "look": "INTERIOR_NEUTRAL",
        "lookOverrides": CLASSROOM_LOOK,
        "shadow": {"focus": [0, 2, -2], "extent": 28},
        "motionBlur": "off",
        "actors": actors,
        "props": BASE_PROPS + list(extra_props),
        "camera": camera,
    }
    if sfx:
        s["sfx"] = list(sfx)
    return s

SFX_DIR = os.path.join(HERE, "..", "..", "sfx")
def ev(kind, at_f=0, gain=0):
    if not os.path.exists(os.path.join(SFX_DIR, f"{kind}.wav")):
        return None
    d = {"type": kind, "at": at_f}
    if gain:
        d["gain"] = gain
    return d

def filter_sfx(*items):
    return [x for x in items if x]

shots = [
    # Beat 1 (0-6s): Wide shot — visible Teacher beside teacher's desk warning Cheese before exiting.
    shot(
        "01_warning_wide",
        0,
        [
            {
                "character": "teacher",
                "pos": [4.8, -5.0],
                "to": [10.5, 2.0],
                "yaw": -45,
                "faces": [{"f": 0, "v": "angryTalk"}, {"f": 55, "v": "blank"}],
                "clips": [{"clip": "pointRight", "at": 0}, {"clip": "walk", "at": 45}],
                "talk": True,
            },
            {
                "character": "cheese",
                "pos": [-2.2, 3.5],
                "yaw": 25,
                "faces": [{"f": 0, "v": "happy"}, {"f": 45, "v": "worried"}],
                "clips": [{"clip": "rest", "at": 0}],
                "talk": False,
            },
        ],
        {
            "fov": 52,
            "keys": [
                {"u": 0, "pos": [1.5, 6.2, 13.5], "target": [-0.5, 3.6, -2.5]},
                {"u": 1, "pos": [0.8, 5.8, 11.8], "target": [-0.8, 3.5, -3.2], "ease": "linear"},
            ],
        },
        extra_props=[],
        sfx=filter_sfx(ev("bell_pop", 0, -4)),
    ),
    # Beat 2 (6-13s): Medium close-up — Cheese routes cleanly around student desks to front of teacher's desk.
    shot(
        "02_sneak_over",
        11,
        [{
            "character": "cheese",
            "path": [[-2.2, 3.5], [-2.0, 0.5], [-1.5, -2.5], [-1.2, -3.6]],
            "faces": [{"f": 0, "v": "smug"}, {"f": 55, "v": "happyArcs"}],
            "clips": [{"clip": "walk", "at": 0}],
            "talk": True,
        }],
        {
            "fov": 48,
            "keys": [
                {"u": 0, "pos": [3.5, 4.8, 8.2], "target": [-2.5, 3.8, 2.0]},
                {"u": 1, "pos": [3.8, 4.6, 2.2], "target": [-1.2, 3.7, -4.0], "ease": "linear"},
            ],
        },
        extra_props=[],
        sfx=filter_sfx(ev("whoosh_quick", 0, -4), ev("pop_soft_in", 20, -4)),
    ),
    # Beat 3 (13-20s): Cheese stands cleanly in front of teacher's desk (zero clipping) and places the red apple.
    shot(
        "03_swap_apple",
        21,
        [{
            "character": "cheese",
            "pos": [-1.2, -3.6],
            "yaw": 180,
            "faces": [{"f": 0, "v": "bigHappy"}, {"f": 60, "v": "smug"}],
            "clips": [{"clip": "presentPlate", "at": 0}, {"clip": "handUpQuick", "at": 70}],
            "talk": True,
        }],
        {
            "fov": 48,
            "keys": [
                {"u": 0, "pos": [3.4, 4.6, 2.6], "target": [-1.0, 3.8, -5.2]},
                {"u": 1, "pos": [2.8, 4.5, 1.8], "target": [-1.1, 3.8, -5.4], "ease": "linear"},
            ],
        },
        extra_props=[{"prop": "red_apple", "at": [-0.3, -6.3], "y": 2.6, "yaw": 0}],
        sfx=filter_sfx(ev("pop_b", 6, -3), ev("click", 25, -4)),
    ),
    # Beat 4 (20-25s): Teacher steps back into the doorway — shocked Cheese defends the apple.
    shot(
        "04_caught_shocked",
        33,
        [
            {
                "character": "teacher",
                "pos": [10.5, 2.5],
                "to": [7.5, 1.0],
                "yaw": -110,
                "faces": [{"f": 0, "v": "angryFrown"}, {"f": 40, "v": "shocked"}],
                "clips": [{"clip": "walk", "at": 0}],
                "talk": True,
            },
            {
                "character": "cheese",
                "pos": [-1.2, -3.6],
                "yaw": 35,
                "faces": [{"f": 0, "v": "shocked"}, {"f": 45, "v": "nervous"}],
                "clips": [{"clip": "shrugOut", "at": 4}],
                "talk": True,
            },
        ],
        {
            "fov": 46,
            "keys": [
                {"u": 0, "pos": [2.2, 4.7, 4.6], "target": [1.0, 4.0, -3.2]},
                {"u": 1, "pos": [1.8, 4.7, 3.8], "target": [0.8, 4.0, -3.5], "ease": "linear"},
            ],
            "shake": [{"f0": 0, "f1": 10, "ampDeg": [0.4, 0.4], "mode": "alt", "decay": 0.75}],
        },
        extra_props=[{"prop": "red_apple", "at": [-0.3, -6.3], "y": 2.6, "yaw": 0}],
        sfx=filter_sfx(ev("click", 0, 0), ev("bell_pop", 2, -2)),
    ),
]

out = {
    "title": "Don't Touch The Desk",
    "audio": "audio/dont-touch-the-desk.wav",
    "names": ["Cheese"],
    "fps": 30,
    "width": 1080,
    "height": 1920,
    "shots": shots,
}
dst = os.path.join(HERE, "story.json")
with open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {dst} ({len(shots)} shots)")
