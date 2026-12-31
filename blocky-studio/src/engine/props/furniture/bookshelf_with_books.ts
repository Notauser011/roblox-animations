import * as THREE from "three";
import { bevelBox, woodMat, matteMat } from "../_parts";

export function buildBookshelfWithBooks(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 6.0, H = p.height ?? 7.6, D = 1.8;
  const wood = woodMat(p.color ?? "#7a5230", 0.56);
  const back = woodMat("#5a3b22", 0.7);
  const colors = ["#c83a32", "#2f64a8", "#3a8c4a", "#e0a224", "#7c4898", "#d86428"];

  g.add(bevelBox(W, H, 0.18, back, 0, H / 2, -D / 2 + 0.09, 0.02));
  for (const sx of [-1, 1]) {
    g.add(bevelBox(0.28, H, D, wood, sx * (W / 2 - 0.14), H / 2, 0, 0.03));
  }
  // Crown molding top + plinth bottom
  g.add(bevelBox(W + 0.25, 0.34, D + 0.2, wood, 0, H - 0.17, 0.04, 0.04));
  g.add(bevelBox(W + 0.12, 0.36, D + 0.08, wood, 0, 0.18, 0.02, 0.03));

  const shelves = 4;
  for (let i = 0; i < shelves; i++) {
    const y = 0.55 + i * ((H - 1.1) / shelves);
    g.add(bevelBox(W - 0.2, 0.22, D - 0.12, wood, 0, y, 0.02, 0.02));
    // Rows of varied books
    for (let b = 0; b < 8; b++) {
      const bh = 1.05 + ((i * 7 + b * 5) % 4) * 0.18;
      const bw = 0.42 + ((i + b) % 2) * 0.14;
      const bx = -W / 2 + 0.65 + b * ((W - 1.3) / 7);
      const book = bevelBox(bw, bh, 1.05, matteMat(colors[(i * 3 + b) % colors.length], 0.68), bx, y + 0.11 + bh / 2, 0.06, 0.02);
      if (b === 6 && i === 1) book.rotation.z = -0.14; // subtle lived-in tilt
      g.add(book);
    }
  }
  return g;
}
