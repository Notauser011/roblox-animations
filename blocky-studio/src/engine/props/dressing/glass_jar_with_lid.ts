import * as THREE from "three";
import { cylPart, glassMat, metalMat, matteMat } from "../_parts";

export function buildGlassJarWithLid(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const R = p.radius ?? 0.45;
  const H = p.height ?? 1.15;
  const glass = glassMat(p.glassColor ?? "#dcf2ff", 0.42);
  const lid = metalMat(p.lidColor ?? "#c89c42", 0.3, 0.78);
  const inner = matteMat(p.fillColor ?? "#ffd448", 0.45);

  // Glass body + shoulder + neck
  g.add(cylPart(R, R * 0.96, H * 0.72, glass, 0, H * 0.36, 0, 18));
  g.add(cylPart(R * 0.68, R, H * 0.16, glass, 0, H * 0.8, 0, 18));
  g.add(cylPart(R * 0.68, R * 0.68, H * 0.12, glass, 0, H * 0.94, 0, 18));
  // Optional glowing/colored contents inside
  if (p.filled !== false) {
    g.add(cylPart(R * 0.78, R * 0.76, H * 0.42, inner, 0, H * 0.25, 0, 14));
  }
  // Threaded metal lid
  g.add(cylPart(R * 0.74, R * 0.74, 0.18, lid, 0, H + 0.08, 0, 18));
  return g;
}
