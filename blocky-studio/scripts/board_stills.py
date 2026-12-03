"""Render individual storyboard stills (swiftshader; --sequence capture is broken on this machine)
usage: python scripts/board_stills.py projects/name-door 0 10 25 40
frames are shot start frames taken from the storyboard; one still per shot index."""
import json, os, subprocess, sys, glob
import cv2, numpy as np

proj = sys.argv[1]
idxs = [int(a) for a in sys.argv[2:]]
sb = json.load(open(os.path.join(proj, "storyboard.json"), encoding="utf-8"))
labels = json.load(open(os.path.join(proj, "board_labels.json"), encoding="utf-8"))
frames = [c["from"] for c in sb["compositions"]] if "compositions" in sb else [s["from"] for s in sb["shots"]]
outdir = os.path.join("out", "_stills")
os.makedirs(outdir, exist_ok=True)

tiles = []
for i in idxs:
    f = frames[i]
    p = os.path.join(outdir, f"shot{i:03d}.jpg")
    print(f"shot {i} frame {f} -> {p}", flush=True)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "Final", p,
                    f"--props={proj}/final.json", f"--frame={f}", "--gl=swiftshader",
                    "--image-format=jpeg", "--scale=0.5"], check=True,
                   stdout=subprocess.DEVNULL)
    im = cv2.imread(p)
    print("   mean", round(float(im.mean()), 1), im.shape, flush=True)
    L = labels[i]
    tile = cv2.resize(im, (300, 400), interpolation=cv2.INTER_AREA)
    bar = np.full((64, 300, 3), 28, np.uint8)
    cv2.putText(bar, f"{L['n']}  {L['t']:.2f}s +{L['dur']:.2f}s  {L['look']}", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (120, 220, 255), 1, cv2.LINE_AA)
    cv2.putText(bar, str(L["camera"])[:44], (6, 37), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1, cv2.LINE_AA)
    cv2.putText(bar, str(L["line"])[:44], (6, 56), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(np.vstack([tile, bar]))

cols = min(4, len(tiles))
while len(tiles) % cols:
    tiles.append(np.zeros_like(tiles[0]))
sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
cv2.imwrite("out/stills_sheet.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 92])
print("sheet -> out/stills_sheet.jpg")
