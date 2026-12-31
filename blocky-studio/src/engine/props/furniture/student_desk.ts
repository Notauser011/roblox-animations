import * as THREE from "three";
import { bevelBox, woodMat, metalMat } from "../_parts";

export function buildStudentDesk(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 3.6, D = p.depth ?? 2.4, H = p.height ?? 2.8;
  const top = woodMat(p.topColor ?? "#d0a46c", 0.44);
  const frame = metalMat(p.frameColor ?? "#525c68", 0.38, 0.6);
  const cubby = metalMat("#3c444e", 0.48, 0.55);

  g.add(bevelBox(W, 0.2, D, top, 0, H - 0.1, 0, 0.05));
  // Under-desk book tray
  g.add(bevelBox(W - 0.4, 0.48, D - 0.4, cubby, 0, H - 0.46, 0, 0.03));
  // 4 tubular metal legs with rubber feet
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      const lx = sx * (W / 2 - 0.28), lz = sz * (D / 2 - 0.26);
      g.add(bevelBox(0.16, H - 0.2, 0.16, frame, lx, (H - 0.2) / 2, lz, 0.04));
      g.add(bevelBox(0.22, 0.1, 0.22, cubby, lx, 0.05, lz, 0.02));
    }
  }
  return g;
}
