import * as THREE from "three";
import { bevelBox, woodMat, metalMat } from "../_parts";

export function buildWoodenTable(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const L = p.length ?? 8.0, W = p.width ?? 4.0, H = p.height ?? 3.2;
  const topWood = woodMat(p.topColor ?? "#b8844c", 0.48);
  const legWood = woodMat(p.color ?? "#8a5c34", 0.62);
  const brace = metalMat("#3c3e44", 0.45, 0.5);

  // Layered beveled tabletop + apron skirt
  g.add(bevelBox(L, 0.28, W, topWood, 0, H - 0.14, 0, 0.06));
  g.add(bevelBox(L - 0.5, 0.36, W - 0.5, legWood, 0, H - 0.44, 0, 0.03));

  // Tapered legs with metal foot caps
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      const lx = sx * (L / 2 - 0.55), lz = sz * (W / 2 - 0.45);
      g.add(bevelBox(0.38, H - 0.42, 0.38, legWood, lx, (H - 0.42) / 2 + 0.12, lz, 0.04));
      g.add(bevelBox(0.42, 0.14, 0.42, brace, lx, 0.07, lz, 0.02));
    }
  }
  // Cross stretcher bar
  g.add(bevelBox(L - 1.2, 0.18, 0.22, legWood, 0, 0.85, 0, 0.03));
  return g;
}
