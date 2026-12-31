import * as THREE from "three";
import { bevelBox, woodMat, matteMat } from "../_parts";

export function buildPosterFrame(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 2.8, H = p.height ?? 3.6;
  const frame = woodMat(p.frameColor ?? "#6a482c", 0.52);
  const paper = matteMat(p.color ?? "#f2e8d2", 0.82);
  const accent = matteMat(p.accentColor ?? "#3c7cb8", 0.68);

  g.add(bevelBox(W - 0.36, H - 0.36, 0.08, paper, 0, 0, 0.05, 0.01));
  // Simple poster graphic block
  g.add(bevelBox(W * 0.58, H * 0.42, 0.04, accent, 0, H * 0.08, 0.1, 0.01));
  g.add(bevelBox(W * 0.52, 0.18, 0.04, matteMat("#e06c28"), 0, -H * 0.24, 0.1, 0.01));
  // Frame bars
  g.add(bevelBox(W, 0.2, 0.2, frame, 0, H / 2 - 0.1, 0.1, 0.03));
  g.add(bevelBox(W, 0.2, 0.2, frame, 0, -H / 2 + 0.1, 0.1, 0.03));
  for (const sx of [-1, 1]) {
    g.add(bevelBox(0.2, H, 0.2, frame, sx * (W / 2 - 0.1), 0, 0.1, 0.03));
  }
  return g;
}
