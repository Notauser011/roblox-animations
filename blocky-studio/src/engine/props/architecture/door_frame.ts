import * as THREE from "three";
import { bevelBox, woodMat, metalMat } from "../_parts";

export function buildDoorFrame(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const W = p.width ?? 3.6, H = p.height ?? 6.2;
  const frame = woodMat(p.frameColor ?? "#6e4828", 0.55);
  const leaf = woodMat(p.doorColor ?? "#9e683a", 0.52);
  const brass = metalMat("#d4b04a", 0.28, 0.85);

  // Jambs + header
  g.add(bevelBox(0.32, H, 0.44, frame, -W / 2 + 0.16, H / 2, 0.22, 0.03));
  g.add(bevelBox(0.32, H, 0.44, frame, W / 2 - 0.16, H / 2, 0.22, 0.03));
  g.add(bevelBox(W + 0.2, 0.36, 0.48, frame, 0, H - 0.18, 0.24, 0.03));
  // Recessed paneled door leaf
  g.add(bevelBox(W - 0.68, H - 0.38, 0.18, leaf, 0, (H - 0.38) / 2, 0.2, 0.02));
  g.add(bevelBox(W - 1.35, 1.9, 0.08, woodMat("#86562e", 0.58), 0, H * 0.68, 0.31, 0.02));
  g.add(bevelBox(W - 1.35, 1.9, 0.08, woodMat("#86562e", 0.58), 0, H * 0.28, 0.31, 0.02));
  // Brass doorknob
  const knob = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10), brass);
  knob.position.set(W / 2 - 0.72, H * 0.46, 0.42);
  knob.castShadow = true;
  g.add(knob);
  return g;
}
