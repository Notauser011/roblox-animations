import * as THREE from "three";
import { bevelBox, woodMat, matteMat } from "../_parts";

export function buildBlackboardWithTray(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 11.0, H = p.height ?? 4.8;
  const frame = woodMat(p.frameColor ?? "#8a5a32", 0.52);
  const slate = matteMat(p.boardColor ?? "#264838", 0.84);
  const chalk = matteMat("#f4f2ec", 0.9);

  // Slate panel recessed inside wooden frame
  g.add(bevelBox(W - 0.6, H - 0.6, 0.16, slate, 0, 0, 0.08, 0.02));
  g.add(bevelBox(W, 0.34, 0.34, frame, 0, H / 2 - 0.17, 0.17, 0.04));
  g.add(bevelBox(W, 0.34, 0.34, frame, 0, -H / 2 + 0.17, 0.17, 0.04));
  for (const sx of [-1, 1]) {
    g.add(bevelBox(0.34, H, 0.34, frame, sx * (W / 2 - 0.17), 0, 0.17, 0.04));
  }
  // Bottom chalk tray + chalk sticks + eraser
  g.add(bevelBox(W * 0.82, 0.16, 0.48, frame, 0, -H / 2 + 0.08, 0.42, 0.03));
  g.add(bevelBox(0.55, 0.1, 0.1, chalk, -1.6, -H / 2 + 0.21, 0.42, 0.02));
  g.add(bevelBox(0.45, 0.1, 0.1, matteMat("#ffe060"), -0.8, -H / 2 + 0.21, 0.44, 0.02));
  g.add(bevelBox(0.85, 0.24, 0.32, matteMat("#383c42"), 1.8, -H / 2 + 0.28, 0.42, 0.03));
  return g;
}
