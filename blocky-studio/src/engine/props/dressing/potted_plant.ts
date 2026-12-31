import * as THREE from "three";
import { cylPart, matteMat } from "../_parts";

export function buildPottedPlant(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const clay = matteMat(p.potColor ?? "#b85c38", 0.78);
  const soil = matteMat("#483222", 0.92);
  const leaf = matteMat(p.leafColor ?? "#3f8c3e", 0.65);

  g.add(cylPart(0.68, 0.48, 1.1, clay, 0, 0.55, 0, 14));
  g.add(cylPart(0.74, 0.7, 0.18, clay, 0, 1.05, 0, 14));
  g.add(cylPart(0.62, 0.62, 0.08, soil, 0, 1.12, 0, 12));

  // Layered leaves
  const fronds: [number, number, number, number, number][] = [
    [0, 1.85, 0, 0.15, 0.5],
    [0.32, 1.72, 0.18, -0.45, 0.42],
    [-0.3, 1.68, 0.22, 0.5, 0.4],
    [0.12, 1.74, -0.34, 0.2, 0.44],
    [-0.24, 1.92, -0.18, 0.35, 0.36],
  ];
  for (const [x, y, z, rz, s] of fronds) {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(s, 0), leaf);
    m.scale.set(0.85, 1.4, 0.85);
    m.position.set(x, y, z);
    m.rotation.z = rz;
    m.castShadow = true;
    m.receiveShadow = true;
    g.add(m);
  }
  return g;
}
