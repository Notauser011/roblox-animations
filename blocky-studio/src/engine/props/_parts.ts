// Shared beveled geometry & PBR material helpers for multi-part prop builders.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";

export const woodMat = (color = "#9e7044", roughness = 0.58) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness: 0.04 });

export const metalMat = (color = "#4a5058", roughness = 0.34, metalness = 0.65) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

export const glassMat = (color = "#d8eef8", opacity = 0.38) =>
  new THREE.MeshPhysicalMaterial({
    color,
    roughness: 0.08,
    metalness: 0.05,
    transmission: 0.45,
    transparent: true,
    opacity,
  });

export const fabricMat = (color = "#4a6484", roughness = 0.86) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness: 0.0 });

export const matteMat = (color: string, roughness = 0.72) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness: 0.02 });

export const bevelBox = (
  w: number,
  h: number,
  d: number,
  mat: THREE.Material,
  x = 0,
  y = 0,
  z = 0,
  radius = 0.04,
) => {
  const r = Math.min(radius, Math.min(w, h, d) * 0.25);
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, r), mat);
  m.position.set(x, y, z);
  m.castShadow = true;
  m.receiveShadow = true;
  return m;
};

export const cylPart = (
  rt: number,
  rb: number,
  h: number,
  mat: THREE.Material,
  x = 0,
  y = 0,
  z = 0,
  seg = 16,
) => {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat);
  m.position.set(x, y, z);
  m.castShadow = true;
  m.receiveShadow = true;
  return m;
};
