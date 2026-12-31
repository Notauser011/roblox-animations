import * as THREE from "three";
import { bevelBox, woodMat, metalMat } from "../_parts";

export function buildChair(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const seatH = p.seatHeight ?? 1.75;
  const wood = woodMat(p.color ?? "#b8824c", 0.5);
  const frame = metalMat(p.frameColor ?? "#4c545e", 0.4, 0.6);

  // Curved-feel layered seat
  g.add(bevelBox(2.1, 0.2, 2.0, wood, 0, seatH, 0, 0.05));
  // Backrest slats
  g.add(bevelBox(2.05, 0.72, 0.18, wood, 0, seatH + 1.35, -0.92, 0.04));
  g.add(bevelBox(1.9, 0.26, 0.16, wood, 0, seatH + 0.68, -0.92, 0.03));
  // Rear uprights + front legs
  for (const sx of [-1, 1]) {
    g.add(bevelBox(0.18, seatH + 1.55, 0.18, frame, sx * 0.88, (seatH + 1.55) / 2, -0.92, 0.04));
    g.add(bevelBox(0.18, seatH, 0.18, frame, sx * 0.88, seatH / 2, 0.82, 0.04));
    g.add(bevelBox(0.14, 0.12, 1.74, frame, sx * 0.88, 0.6, -0.05, 0.02));
  }
  return g;
}
