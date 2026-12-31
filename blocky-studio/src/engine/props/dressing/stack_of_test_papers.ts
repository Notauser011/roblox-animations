import * as THREE from "three";
import { bevelBox, matteMat } from "../_parts";

export function buildStackOfTestPapers(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 1.45;
  const D = p.depth ?? 1.9;
  const sheets = p.sheets ?? 6;
  const paper = matteMat(p.color ?? "#f5f4ef", 0.85);
  const altPaper = matteMat("#eae7de", 0.88);
  const ink = matteMat("#5c6370", 0.9);
  const redMark = matteMat("#d43232", 0.65);

  const h = 0.045;
  for (let i = 0; i < sheets; i++) {
    const s = bevelBox(W, h, D, i % 2 === 0 ? paper : altPaper, 0, h * 0.5 + i * h, 0, 0.01);
    s.rotation.y = ((i % 3) - 1) * 0.045;
    g.add(s);
  }

  const topY = sheets * h + 0.008;
  // Simple printed lines on the top test sheet
  for (const lz of [-0.55, -0.25, 0.05, 0.35, 0.62]) {
    const line = bevelBox(W * 0.68, 0.012, 0.055, ink, -0.05, topY, lz, 0.004);
    g.add(line);
  }
  // Red grade mark in top-right corner ("A+" / check accent)
  g.add(bevelBox(0.28, 0.016, 0.22, redMark, W * 0.28, topY + 0.002, -D * 0.32, 0.004));
  return g;
}
