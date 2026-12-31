import * as THREE from "three";
import { cylPart, bevelBox, metalMat, matteMat } from "../_parts";

export function buildWallClock(p: Record<string, any> = {}): THREE.Group {
  const g = new THREE.Group();
  const R = p.radius ?? 1.0;
  const rim = metalMat(p.rimColor ?? "#363c44", 0.32, 0.7);
  const face = matteMat("#f8f6f0", 0.4);
  const hand = metalMat("#1c1e22", 0.35, 0.6);

  const body = cylPart(R, R, 0.26, rim, 0, 0, 0.13, 24);
  body.rotation.x = Math.PI / 2;
  g.add(body);

  const dial = cylPart(R * 0.86, R * 0.86, 0.06, face, 0, 0, 0.25, 24);
  dial.rotation.x = Math.PI / 2;
  g.add(dial);

  // Hour ticks
  for (let i = 0; i < 12; i++) {
    const a = (i * Math.PI * 2) / 12;
    const tick = bevelBox(0.06, i % 3 === 0 ? 0.18 : 0.1, 0.04, hand, Math.sin(a) * R * 0.72, Math.cos(a) * R * 0.72, 0.29, 0.01);
    tick.rotation.z = -a;
    g.add(tick);
  }
  // Hour + minute hands
  const hr = bevelBox(0.08, R * 0.45, 0.04, hand, 0.12, 0.14, 0.3, 0.01);
  hr.rotation.z = -0.7;
  g.add(hr);
  const min = bevelBox(0.06, R * 0.65, 0.04, hand, -0.02, 0.26, 0.32, 0.01);
  min.rotation.z = 0.25;
  g.add(min);
  return g;
}
