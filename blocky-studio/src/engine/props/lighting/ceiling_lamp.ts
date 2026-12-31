import * as THREE from "three";
import { cylPart, metalMat } from "../_parts";

export function buildCeilingLamp(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const metal = metalMat(p.color ?? "#3a4048", 0.35, 0.72);
  const glowColor = p.glowColor ?? "#fff4d6";
  const bulb = new THREE.MeshStandardMaterial({
    color: glowColor,
    emissive: new THREE.Color(glowColor),
    emissiveIntensity: p.intensity ?? 1.2,
    roughness: 0.25,
  });

  // Ceiling canopy mount at top (y = 0..0.18)
  g.add(cylPart(0.42, 0.36, 0.18, metal, 0, -0.09, 0, 14));
  // Rod / stem
  g.add(cylPart(0.06, 0.06, 0.62, metal, 0, -0.49, 0, 10));
  // Wide flared shade
  g.add(cylPart(0.45, 1.55, 0.48, metal, 0, -0.96, 0, 20));
  // Glowing diffuser bulb inside shade
  const globe = new THREE.Mesh(new THREE.SphereGeometry(0.42, 16, 12), bulb);
  globe.position.y = -1.16;
  g.add(globe);
  return g;
}
