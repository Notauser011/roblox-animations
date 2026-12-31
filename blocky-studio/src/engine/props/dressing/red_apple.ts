import * as THREE from "three";
import { cylPart, matteMat, woodMat } from "../_parts";

export function buildRedApple(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const R = p.radius ?? 0.34;
  const appleMat = new THREE.MeshPhysicalMaterial({
    color: p.color ?? "#d82626",
    roughness: 0.22,
    metalness: 0.02,
    clearcoat: 0.75,
    clearcoatRoughness: 0.18,
  });
  const stemMat = woodMat(p.stemColor ?? "#5c3a21", 0.7);
  const leafMat = matteMat(p.leafColor ?? "#3a9a36", 0.55);

  // Glossy slightly squashed apple body
  const body = new THREE.Mesh(new THREE.SphereGeometry(R, 20, 16), appleMat);
  body.scale.set(1.04, 0.94, 1.04);
  body.position.y = R * 0.92;
  body.castShadow = true;
  body.receiveShadow = true;
  g.add(body);

  // Subtle top stem
  const stem = cylPart(0.028, 0.04, 0.24, stemMat, 0, R * 1.88, 0, 8);
  stem.rotation.z = -0.18;
  g.add(stem);

  // Small angled leaf
  const leaf = new THREE.Mesh(new THREE.SphereGeometry(0.14, 12, 8), leafMat);
  leaf.scale.set(1.4, 0.22, 0.7);
  leaf.position.set(0.14, R * 1.86, 0);
  leaf.rotation.z = 0.42;
  leaf.castShadow = true;
  g.add(leaf);
  return g;
}
