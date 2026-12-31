import * as THREE from "three";
import { bevelBox, matteMat } from "../_parts";

export function buildGoldenCheeseSlice(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const s = p.scale ?? 1.0;
  const body = matteMat(p.color ?? "#ffca28", 0.35);
  const rind = matteMat(p.rindColor ?? "#e59a10", 0.45);
  const hole = matteMat("#b87208", 0.72);

  // Wedge-like triangular prism using ExtrudeGeometry for a crisp cheese slice
  const shape = new THREE.Shape();
  shape.moveTo(-0.32 * s, 0);
  shape.lineTo(0.32 * s, 0);
  shape.lineTo(0.02 * s, 0.52 * s);
  shape.closePath();

  const geo = new THREE.ExtrudeGeometry(shape, {
    depth: 0.16 * s,
    bevelEnabled: true,
    bevelThickness: 0.025 * s,
    bevelSize: 0.025 * s,
    bevelSegments: 2,
  });
  geo.center();
  const mesh = new THREE.Mesh(geo, body);
  mesh.position.y = 0.28 * s;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  g.add(mesh);

  // Darker rind strip along the back edge
  g.add(bevelBox(0.68 * s, 0.07 * s, 0.2 * s, rind, 0, 0.05 * s, 0, 0.02 * s));

  // Classic recessed cheese holes
  const holeGeo = new THREE.CylinderGeometry(0.055 * s, 0.055 * s, 0.23 * s, 12);
  holeGeo.rotateX(Math.PI / 2);
  for (const [hx, hy, hr] of [
    [-0.1 * s, 0.19 * s, 1.0],
    [0.08 * s, 0.25 * s, 0.8],
    [-0.01 * s, 0.36 * s, 0.65],
  ]) {
    const h = new THREE.Mesh(holeGeo, hole);
    h.scale.set(hr, hr, 1);
    h.position.set(hx, hy, 0);
    g.add(h);
  }
  return g;
}
