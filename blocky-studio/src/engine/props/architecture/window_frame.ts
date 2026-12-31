import * as THREE from "three";
import { bevelBox, woodMat, glassMat } from "../_parts";

export function buildWindowFrame(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 4.6, H = p.height ?? 4.2;
  const trim = woodMat(p.frameColor ?? "#e8e4dc", 0.5);
  const pane = glassMat("#a8d8f8", 0.52);

  g.add(bevelBox(W - 0.4, H - 0.4, 0.08, pane, 0, 0, 0.12, 0.01));
  // Outer frame + sill
  g.add(bevelBox(W, 0.28, 0.36, trim, 0, H / 2 - 0.14, 0.18, 0.03));
  g.add(bevelBox(W + 0.36, 0.28, 0.52, trim, 0, -H / 2 + 0.14, 0.24, 0.04));
  for (const sx of [-1, 1]) {
    g.add(bevelBox(0.28, H, 0.36, trim, sx * (W / 2 - 0.14), 0, 0.18, 0.03));
  }
  // Cross mullions
  g.add(bevelBox(0.14, H - 0.4, 0.18, trim, 0, 0, 0.18, 0.02));
  g.add(bevelBox(W - 0.4, 0.14, 0.18, trim, 0, 0, 0.18, 0.02));
  return g;
}
