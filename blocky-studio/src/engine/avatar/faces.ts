// Flat hand-drawn face decals. Coordinates are (u, v) in the head's front bounding square (0..1, origin top-left),
// measured on the reference: eye centres (0.33, 0.44) / (0.67, 0.44), eye radius 0.115, mouth centre (0.5, 0.85),
// line width 0.022. A face is a combination of eyes + brows + mouth; expressions are named combinations.
export type Eyes = "open" | "closedWavy" | "arcs" | "hollow" | "halfLid" | "chevron" | "dots" | "lines";
export type Brows = "none" | "angry" | "worried" | "oneArch";
export type Mouth = "smallD" | "bigD" | "frown" | "dash" | "smirk" | "grit" | "teethGrid" | "zigzag" | "smileU" | "wideU" | "o" | "scream" | "wavy";
export type FaceSpec = { eyes: Eyes; brows?: Brows; mouth: Mouth; look?: [number, number]; cheeks?: boolean };
/** per-frame changes laid over an expression: a talking mouth, a blink, where the eyes look */
export type FaceOpts = { mouth?: Mouth; blink?: boolean; look?: [number, number] };
const LOCKED_MOUTHS: Mouth[] = ["scream", "grit", "teethGrid", "zigzag"]; // too specific to be replaced by a talking mouth
const BLINKABLE: Eyes[] = ["open", "halfLid", "hollow", "dots"];
export const faceKey = (name: string, o?: FaceOpts) => name + (o?.mouth ?? "") + (o?.blink ? "b" : "") + (o?.look ? o.look.join(",") : "");

export const EXPRESSIONS: Record<string, FaceSpec> = {
  neutralTalk: { eyes: "arcs", mouth: "bigD" }, // minimalist Roblox ^^ + open red D
  laugh: { eyes: "arcs", mouth: "bigD" }, // E02
  bigHappy: { eyes: "arcs", mouth: "bigD" }, // E03
  happy: { eyes: "arcs", mouth: "bigD" },
  angryTalk: { eyes: "dots", brows: "angry", mouth: "smallD" }, // E04
  angryFrown: { eyes: "dots", brows: "angry", mouth: "frown" }, // E05
  angry: { eyes: "dots", brows: "angry", mouth: "frown" },
  smug: { eyes: "arcs", brows: "oneArch", mouth: "smirk" }, // E06
  hollowShock: { eyes: "dots", brows: "worried", mouth: "o" }, // E07 minimalist shock
  shocked: { eyes: "dots", brows: "worried", mouth: "o" },
  deadpan: { eyes: "lines", mouth: "wavy" }, // E08
  blank: { eyes: "dots", mouth: "dash" }, // E09
  worried: { eyes: "dots", brows: "worried", mouth: "frown", look: [0.02, 0] }, // E10
  sad: { eyes: "dots", brows: "worried", mouth: "frown" },
  disgust: { eyes: "chevron", mouth: "o" }, // E11
  scream: { eyes: "dots", brows: "worried", mouth: "o" }, // E12
  nervous: { eyes: "dots", brows: "worried", mouth: "zigzag" }, // E13
  grittedAngry: { eyes: "dots", brows: "angry", mouth: "dash" }, // E14
  happyArcs: { eyes: "arcs", mouth: "smileU" }, // E15
  dotSmile: { eyes: "dots", mouth: "wideU" }, // E16
  cheeseGrin: { eyes: "arcs", mouth: "bigD" }, // Cheese default: ^ ^ + red D mouth
  eyesClosedTalk: { eyes: "lines", mouth: "smallD" },
  mouthSmall: { eyes: "dots", mouth: "o" },
  talking: { eyes: "arcs", mouth: "smallD" },
};

const INK = "#111111";
const MOUTH_RED = "#E62020";

/** draw a clean minimalist Roblox face on a square canvas of side S (transparent background) */
export const drawFace = (g: CanvasRenderingContext2D, S: number, base: FaceSpec, opts: FaceOpts = {}) => {
  const spec: FaceSpec = { ...base };
  if (opts.mouth && !LOCKED_MOUTHS.includes(spec.mouth)) spec.mouth = opts.mouth;
  if (opts.blink && BLINKABLE.includes(spec.eyes)) spec.eyes = "lines";
  if (opts.look) spec.look = opts.look;
  const P = (u: number) => u * S;
  const lw = 0.042 * S;
  g.lineCap = "round"; g.lineJoin = "round"; g.lineWidth = lw; g.strokeStyle = INK; g.fillStyle = INK;
  const ex = [0.33, 0.67], ey = 0.44;
  const [lx, ly] = spec.look ?? [0, 0];
  const line = (pts: [number, number][]) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(P(x), P(y)) : g.moveTo(P(x), P(y)))); g.stroke(); };

  ex.forEach((cx, i) => {
    const side = i === 0 ? -1 : 1; // -1 = viewer's left eye
    switch (spec.eyes) {
      case "arcs":
      case "closedWavy":
        // Bold clean inverted-V (^^) with rounded stroke caps
        line([[cx - 0.095, ey + 0.04], [cx, ey - 0.065], [cx + 0.095, ey + 0.04]]);
        break;
      case "lines":
        line([[cx - 0.08, ey + 0.01], [cx + 0.08, ey + 0.01]]);
        break;
      case "chevron":
        line([[cx - side * 0.08, ey - 0.06], [cx + side * 0.08, ey], [cx - side * 0.08, ey + 0.06]]);
        break;
      case "open":
      case "hollow":
      case "halfLid":
      case "dots":
        // Simple crisp black Roblox dot eyes (no white sclera, no giant black ovals)
        g.fillStyle = INK;
        g.beginPath();
        g.ellipse(P(cx + lx), P(ey + ly), P(0.036), P(0.056), 0, 0, Math.PI * 2);
        g.fill();
        break;
    }
    g.lineWidth = lw * 0.9;
    switch (spec.brows) {
      case "angry": line([[cx + side * 0.10, ey - 0.12], [cx - side * 0.08, ey - 0.075]]); break;
      case "worried": line([[cx + side * 0.09, ey - 0.09], [cx - side * 0.08, ey - 0.135]]); break;
      case "oneArch":
        if (i === 1) { g.beginPath(); g.moveTo(P(cx - 0.08), P(ey - 0.11)); g.quadraticCurveTo(P(cx), P(ey - 0.17), P(cx + 0.08), P(ey - 0.11)); g.stroke(); }
        break;
    }
    g.lineWidth = lw;
  });

  const mx = 0.5, my = 0.72;
  const openRedD = (w: number, h: number) => {
    // Vertically oriented open D-shaped laughing mouth: thick #111111 outline + solid #E62020 red fill, NO white teeth
    g.fillStyle = MOUTH_RED;
    g.strokeStyle = INK;
    g.lineWidth = 0.038 * S;
    g.beginPath();
    g.moveTo(P(mx - w / 2), P(my - h / 2));
    g.lineTo(P(mx + w / 2), P(my - h / 2));
    g.quadraticCurveTo(P(mx + w / 2), P(my + h * 0.72), P(mx), P(my + h * 0.65));
    g.quadraticCurveTo(P(mx - w / 2), P(my + h * 0.72), P(mx - w / 2), P(my - h / 2));
    g.closePath();
    g.fill();
    g.stroke();
    g.fillStyle = INK;
  };
  switch (spec.mouth) {
    case "smallD": openRedD(0.22, 0.18); break;
    case "bigD": openRedD(0.28, 0.28); break;
    case "frown": g.beginPath(); g.moveTo(P(mx - 0.09), P(my + 0.04)); g.quadraticCurveTo(P(mx), P(my - 0.06), P(mx + 0.09), P(my + 0.04)); g.stroke(); break;
    case "dash": line([[mx - 0.065, my], [mx + 0.065, my]]); break;
    case "wavy": g.beginPath(); g.moveTo(P(mx - 0.07), P(my)); g.quadraticCurveTo(P(mx - 0.035), P(my - 0.03), P(mx), P(my)); g.quadraticCurveTo(P(mx + 0.035), P(my + 0.03), P(mx + 0.07), P(my)); g.stroke(); break;
    case "smirk": g.beginPath(); g.moveTo(P(mx - 0.07), P(my + 0.01)); g.quadraticCurveTo(P(mx + 0.02), P(my + 0.04), P(mx + 0.09), P(my - 0.035)); g.stroke(); break;
    case "grit":
    case "teethGrid":
      line([[mx - 0.08, my], [mx + 0.08, my]]);
      break;
    case "zigzag": line([[mx - 0.07, my], [mx - 0.035, my - 0.03], [mx, my + 0.02], [mx + 0.035, my - 0.03], [mx + 0.07, my]]); break;
    case "smileU": g.beginPath(); g.moveTo(P(mx - 0.09), P(my - 0.02)); g.quadraticCurveTo(P(mx), P(my + 0.08), P(mx + 0.09), P(my - 0.02)); g.stroke(); break;
    case "wideU": g.beginPath(); g.moveTo(P(mx - 0.13), P(my - 0.03)); g.quadraticCurveTo(P(mx), P(my + 0.10), P(mx + 0.13), P(my - 0.03)); g.stroke(); break;
    case "o":
    case "scream":
      // Bold black open O mouth
      g.strokeStyle = INK;
      g.lineWidth = 0.038 * S;
      g.fillStyle = MOUTH_RED;
      g.beginPath();
      g.ellipse(P(mx), P(my), P(0.068), P(0.09), 0, 0, Math.PI * 2);
      g.fill();
      g.stroke();
      g.fillStyle = INK;
      break;
  }
};
