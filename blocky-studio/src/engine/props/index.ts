// PROP LIBRARY — named, reusable scenery objects. Every prop is a builder that returns a THREE.Group
// sized in studs (an avatar is ~5.2 studs tall, feet at y = 0, facing +Z). Props are placed from the
// shot data: shot "props" = [{ prop: "oven", at: [-3, -4], yaw: 30, open: 0.7 }, ...] (see schema/shots.ts).
// Unknown ids fail loudly through the Registry, exactly like sets and clips.
//
// ADDING A PROP: build boxes/cylinders, set shadows with the `sh` helper, return ONE group whose origin
// sits ON THE GROUND at the prop's centre, then register it. Keep the style blocky and flat-coloured.
import * as THREE from "three";
import { Registry } from "../core/registry";

const d2r = Math.PI / 180;
const std = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial({ roughness: 0.85, metalness: 0, ...o });
const sh = (m: THREE.Mesh) => { m.castShadow = true; m.receiveShadow = true; return m; };
const box = (w: number, h: number, d: number, mat: THREE.Material, x = 0, y = 0, z = 0) =>
  sh(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat)).translateX(x).translateY(y).translateZ(z);
const cyl = (rt: number, rb: number, h: number, mat: THREE.Material, x = 0, y = 0, z = 0, seg = 12) =>
  sh(new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat)).translateX(x).translateY(y).translateZ(z);

export type PropBuilder = (p: Record<string, any>) => THREE.Group;
export const props = new Registry<PropBuilder>("prop");

/** props carried in a hand (actor "prop" field; anchored at the hand, +Y is along the arm toward the shoulder) */
export const handProps = new Registry<(color?: string) => THREE.Group>("hand prop");

// ---- buildings -------------------------------------------------------------
props.add("house", (p) => {
  const g = new THREE.Group();
  const W = p.width ?? 14, D = p.depth ?? 10, H = p.height ?? 8, roofH = p.roofHeight ?? 4;
  const wall = std({ color: p.color ?? "#c8a878" }), roof = std({ color: p.roofColor ?? "#8a4432" });
  g.add(box(W, H, D, wall, 0, H / 2, 0));
  const r1 = box(Math.SQRT2 * W * 0.62, 0.5, D * 1.15, roof); r1.position.set(-W * 0.27, H + roofH / 2 - 0.25, 0); r1.rotation.z = 33 * d2r; g.add(r1);
  const r2 = box(Math.SQRT2 * W * 0.62, 0.5, D * 1.15, roof); r2.position.set(W * 0.27, H + roofH / 2 - 0.25, 0); r2.rotation.z = -33 * d2r; g.add(r2);
  const doorMat = std({ color: p.doorColor ?? "#5a3a24" });
  g.add(box(2.6, 4.6, 0.3, doorMat, p.doorX ?? 0, 2.3, D / 2 + 0.05));
  return g;
});

props.add("shopFront", (p) => {
  const g = new THREE.Group();
  const W = p.width ?? 16, D = p.depth ?? 10, H = p.height ?? 8;
  const wall = std({ color: p.color ?? "#d8b078" }), trim = std({ color: p.trimColor ?? "#7a4830" });
  g.add(box(W, H, D, wall, 0, H / 2, 0));
  // wide window opening filled with a slightly lit pane + awning over it
  g.add(box(W * 0.62, 3.2, 0.25, std({ color: "#e8eef2", roughness: 0.3 }), 0, 2.6, D / 2 + 0.1));
  const stripes = p.stripes ?? 9, awn = new THREE.Group();
  for (let i = 0; i < stripes; i++)
    awn.add(box((W * 0.7) / stripes, 0.16, 2.6, std({ color: i % 2 ? "#e04828" : "#f2ede4" }), -W * 0.35 + (i + 0.5) * (W * 0.7 / stripes), H - 1.4, D / 2 + 1.1));
  awn.rotation.x = -18 * d2r; g.add(awn);
  g.add(box(W * 0.55, 1.1, 0.2, trim, 0, H - 0.4, D / 2 + 0.05)); // sign board
  g.add(box(2.6, 4.6, 0.3, trim, W * 0.32, 2.3, D / 2 + 0.05));
  return g;
});

props.add("oven", (p) => {
  // brick oven with an arched mouth and a hinged iron door: open 0..1 swings the door down/aside
  const g = new THREE.Group();
  const W = p.width ?? 4.4, D = p.depth ?? 3.2, H = p.height ?? 4.2;
  const brick = std({ color: p.color ?? "#6a4438", flatShading: true }), iron = std({ color: p.doorColor ?? "#2c2c30", roughness: 0.5, metalness: 0.35 });
  g.add(box(W, H, D, brick, 0, H / 2, 0));
  g.add(box(W * 0.62, 2.4, 0.4, std({ color: "#0e0c0a" }), 0, 1.35, D / 2 + 0.06));                 // dark mouth
  g.add(box(W * 0.74, 0.5, D * 0.74, std({ color: p.topColor ?? "#3a3a40" }), 0, H + 0.25, 0));      // heavy lid slab
  const door = new THREE.Group();
  door.add(box(W * 0.66, 2.3, 0.18, iron, 0, 1.15, 0));                                            // door leaf above the hinge
  door.add(box(W * 0.3, 0.25, 0.24, std({ color: "#101014" }), 0, 1.5, 0.05));                     // handle bar
  const open = Math.min(1, Math.max(0, p.open ?? 0));                                              // 0 = closed, 1 = flat open
  door.position.set(0, 0.12, D / 2 + 0.2);                                                         // hinge along the bottom edge
  door.rotation.x = -open * 88 * d2r;                                                              // drops forward, never through the floor
  g.add(door);
  return g;
});

props.add("doorFrame", (p) => {
  const g = new THREE.Group();
  const W = p.width ?? 3.6, H = p.height ?? 5.2, open = Math.min(1, Math.max(0, p.open ?? 0));
  const wood = std({ color: p.frameColor ?? "#8a5a34" }), leaf = std({ color: p.doorColor ?? "#a06a3c" });
  g.add(box(0.4, H, 0.5, wood, -W / 2, H / 2, 0));
  g.add(box(0.4, H, 0.5, wood, W / 2, H / 2, 0));
  g.add(box(W + 0.4, 0.45, 0.5, wood, 0, H + 0.2, 0));
  const door = new THREE.Group();
  door.add(box(W - 0.5, H - 0.5, 0.16, leaf, (W - 0.5) / 2 + 0.05, (H - 0.5) / 2, 0));
  door.add(cyl(0.09, 0.09, 0.6, std({ color: "#d8cfc0", metalness: 0.4, roughness: 0.4 }), W - 0.85, (H - 0.5) / 2, 0.16, 8).rotateX(Math.PI / 2));
  door.position.set(-W / 2 + 0.2, 0, 0);
  door.rotation.y = open * 100 * d2r;
  g.add(door);
  return g;
});

props.add("well", (p) => {
  const g = new THREE.Group();
  const R = p.radius ?? 2.2, stone = std({ color: p.color ?? "#9a9a94", flatShading: true }), wood = std({ color: "#6a4a30" });
  g.add(cyl(R, R + 0.15, 2.4, stone, 0, 1.2, 0, 14));
  g.add(cyl(R - 0.4, R - 0.4, 0.2, std({ color: "#181a1c" }), 0, 2.45, 0, 12));
  for (const sx of [-1, 1]) g.add(box(0.35, 4.6, 0.35, wood, sx * R, 2.3, 0));
  const roof = box(R * 3, 0.4, R * 1.6, std({ color: p.roofColor ?? "#7a4432" }), 0, 5.2, 0); roof.rotation.z = 8 * d2r; g.add(roof);
  g.add(box(0.18, 0.18, R * 2.2, wood, 0, 4.3, 0));
  g.add(cyl(0.14, 0.14, 0.9, wood, 0, 4.0, 0, 8).rotateZ(Math.PI / 2));
  g.add(cyl(0.06, 0.06, 2.6, std({ color: "#c8b896" }), 0, 3.2, 0, 6)); // rope
  return g;
});

props.add("streetLamp", (p) => {
  const g = new THREE.Group();
  const iron = std({ color: "#26262a", roughness: 0.55, metalness: 0.3 });
  const H = p.height ?? 8;
  g.add(cyl(0.55, 0.7, 0.5, iron, 0, 0.25, 0, 10));
  g.add(cyl(0.16, 0.22, H, iron, 0, H / 2, 0, 8));
  g.add(box(1.1, 1.3, 1.1, std({ color: p.glowColor ?? "#f8e8b0", emissive: p.glowColor ?? "#f8e8b0", emissiveIntensity: p.glow ?? 0.85 }), 0, H + 0.5, 0));
  g.add(box(1.5, 0.2, 1.5, iron, 0, H + 1.25, 0));
  return g;
});

props.add("fence", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#8a6a48" });
  const L = p.length ?? 12, n = Math.max(2, Math.round(L / 3));
  for (let i = 0; i <= n; i++) g.add(box(0.3, 3.4, 0.3, wood, -L / 2 + (i * L) / n, 1.7, 0));
  for (const y of [1.0, 2.6]) g.add(box(L, 0.24, 0.16, wood, 0, y, 0.16));
  return g;
});

// ---- furniture -------------------------------------------------------------
props.add("table", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#c8a468", roughness: 0.6 });
  const L = p.length ?? 12, W = p.width ?? 5, H = p.height ?? 3;
  g.add(box(L, 0.3, W, wood, 0, H, 0));
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) g.add(box(0.45, H, 0.45, wood, x * (L / 2 - 0.55), H / 2, z * (W / 2 - 0.45)));
  return g;
});

props.add("chair", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#a87648", roughness: 0.6 });
  const H = p.height ?? 3.6;
  g.add(box(2.6, 0.25, 2.5, wood, 0, H * 0.62, 0));
  g.add(box(2.4, H * 0.5, 0.25, wood, 0, H * 0.62 + H * 0.25, -1.15));
  for (const [x, z] of [[-1.05, -1.0], [1.05, -1.0], [-1.05, 1.0], [1.05, 1.0]]) g.add(box(0.26, H * 0.62, 0.26, wood, x, H * 0.31, z));
  return g;
});

props.add("bench", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#9a7248" });
  const L = p.length ?? 9;
  g.add(box(L, 0.3, 2.2, wood, 0, 1.7, 0));
  for (const x of [-L / 2 + 0.6, L / 2 - 0.6]) g.add(box(0.35, 1.7, 1.8, wood, x, 0.85, 0));
  return g;
});

props.add("counter", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#b08858" }), top = std({ color: p.topColor ?? "#e2d8c4", roughness: 0.5 });
  const L = p.length ?? 10, D = p.depth ?? 3.4, H = p.height ?? 3.6;
  g.add(box(L, H - 0.3, D, wood, 0, (H - 0.3) / 2, 0));
  g.add(box(L + 0.5, 0.35, D + 0.4, top, 0, H, 0));
  return g;
});

props.add("shelf", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#a8804e" });
  const W = p.width ?? 8, H = p.height ?? 7;
  for (let i = 0; i < (p.boards ?? 3); i++) {
    const y = 1.2 + (i * (H - 1.2)) / (p.boards ?? 3);
    g.add(box(W, 0.25, 1.8, wood, 0, y, 0));
    const jars = p.jars ?? 4;
    for (let j = 0; j < jars; j++)
      g.add(cyl(0.45, 0.45, 0.9, std({ color: j % 2 ? "#d8c8a0" : p.jarColor ?? "#c8a060", roughness: 0.4 }), -W / 2 + 1 + (j * (W - 2)) / Math.max(1, jars - 1), y + 0.55, 0, 10));
  }
  return g;
});

props.add("stool", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#a87648" });
  g.add(cyl(1.0, 1.1, 0.3, wood, 0, 2.0, 0, 10));
  for (let i = 0; i < 3; i++) { const a = (i * 2 * Math.PI) / 3; g.add(box(0.26, 2.0, 0.26, wood, Math.cos(a) * 0.7, 1.0, Math.sin(a) * 0.7).rotateY(-a)); }
  return g;
});

props.add("marketStall", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: "#8a6242" }), cloth = std({ color: p.color ?? "#d04838", roughness: 0.9 });
  const W = p.width ?? 10, D = p.depth ?? 4;
  for (const [x, z] of [[-W / 2, -D / 2], [W / 2, -D / 2], [-W / 2, D / 2], [W / 2, D / 2]]) g.add(box(0.35, 6.5, 0.35, wood, x, 3.25, z));
  const canopy = box(W + 1.2, 0.22, D + 1.6, cloth, 0, 6.6, 0); canopy.rotation.x = -8 * d2r; g.add(canopy);
  g.add(box(W, 0.35, D * 0.55, std({ color: "#c8a068" }), 0, 3.4, -D * 0.12));
  for (let i = 0; i < (p.goods ?? 6); i++)
    g.add(cyl(0.5, 0.6, 0.7, std({ color: ["#e0b03c", "#c84830", "#7aa048", "#d88028"][i % 4] }), -W / 2 + 1.2 + (i * (W - 2.4)) / Math.max(1, (p.goods ?? 6) - 1), 3.95, -D * 0.12, 8));
  return g;
});

props.add("signBoard", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: "#7a5a3a" });
  g.add(box(0.3, 5.0, 0.3, wood, 0, 2.5, 0));
  const board = box(p.width ?? 5, p.height ?? 2.4, 0.2, std({ color: p.color ?? "#e8dcc0" }), 0, 4.4, 0.1);
  board.rotation.y = (p.tilt ?? 4) * d2r;
  g.add(board);
  return g;
});

/** a carved name: 3-6 letter blocks with gaps, read as a short word from a few studs away */
const carveWord = (g: THREE.Group, x: number, y: number, z: number, width: number, mat: THREE.Material, seed: number) => {
  const n = 3 + (seed % 4);
  const gw = width / n;
  for (let k = 0; k < n; k++) {
    const h = 0.34 + ((seed * 7 + k * 13) % 5) * 0.05;
    const w = gw * (0.5 + ((seed * 5 + k * 3) % 3) * 0.1);
    g.add(box(w, h, 0.08, mat, x - width / 2 + gw * (k + 0.5), y, z));
  }
};

props.add("nameWall", (p) => {
  // a stone wall of carved family names: the town's list above, the real one below
  const g = new THREE.Group();
  const W = p.width ?? 12, H = p.height ?? 6, D = p.depth ?? 0.9;
  const stone = std({ color: p.color ?? "#9a968c", flatShading: true });
  const face = std({ color: p.faceColor ?? "#c2bcae", flatShading: true });
  const trim = std({ color: p.trimColor ?? "#7d796f", flatShading: true });
  g.add(box(W, H, D, stone, 0, H / 2, 0));
  // recessed panel with a raised frame, so the wall reads as a monument, not a slab
  g.add(box(W * 0.92, H * 0.84, 0.14, face, 0, H / 2, D / 2 + 0.02));
  for (const [bw, bh, bx, by] of [[W * 0.98, 0.34, 0, H * 0.93], [W * 0.98, 0.34, 0, H * 0.07],
                                  [0.4, H * 0.9, -W * 0.47, H / 2], [0.4, H * 0.9, W * 0.47, H / 2]] as [number, number, number, number][])
    g.add(box(bw, bh, 0.3, trim, bx, by, D / 2 + 0.1));
  g.add(box(W * 1.06, 0.5, D * 1.5, trim, 0, H + 0.2, 0));      // cap
  g.add(box(W * 1.04, 0.42, D * 1.3, trim, 0, 0.2, 0));         // plinth

  const carveMat = std({ color: p.carveColor ?? "#4e4a42" });
  const markCarve = std({ color: p.markColor ?? "#f6efdd", emissive: new THREE.Color(p.markColor ?? "#f6efdd"), emissiveIntensity: 0.35 });
  const rows = p.rows ?? 6, cols = p.cols ?? 2, blank = p.blank, mark = p.mark;
  let i = 0;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++, i++) {
    if (blank === i) continue;                       // one uncut line: the family the town forgot
    const w = (W / cols) * (0.42 + 0.3 * (((i * 37) % 11) / 10));
    const x = (c - (cols - 1) / 2) * (W / cols) * 0.86;
    const y = H * 0.8 - r * (H * 0.66 / Math.max(1, rows - 1));
    carveWord(g, x, y, D / 2 + (i === mark ? 0.13 : 0.1), w, i === mark ? markCarve : carveMat, i + 1);
  }
  return g;
});

props.add("rope", (p) => {
  // a coil on the ground, or one taut line when something has been thrown round a thing
  const g = new THREE.Group();
  const fibre = std({ color: p.color ?? "#c9b48a" });
  if (p.taut) {
    const L = p.length ?? 10, rise = p.rise ?? 25;
    const line = cyl(0.12, 0.12, L, fibre, 0, Math.sin(rise * d2r) * L / 2, Math.cos(rise * d2r) * L / 2, 6);
    line.rotation.x = -rise * d2r;
    g.add(line);
  } else {
    const R = p.radius ?? 1.1;
    for (let i = 0; i < 3; i++) {
      const t = sh(new THREE.Mesh(new THREE.TorusGeometry(R - i * 0.12, 0.13, 6, 18), fibre));
      t.rotation.x = Math.PI / 2; t.position.y = 0.14 + i * 0.18;
      g.add(t);
    }
  }
  return g;
});

props.add("stairs", (p) => {
  // stone steps going down away from the camera (origin on the top step)
  const g = new THREE.Group();
  const stone = std({ color: p.color ?? "#9a978e", flatShading: true });
  const n = p.steps ?? 6, w = p.width ?? 6, rise = p.rise ?? 0.8, run = p.run ?? 1.4;
  for (let i = 0; i < n; i++) g.add(box(w, rise, run, stone, 0, -i * rise - rise / 2, -i * run));
  return g;
});

// ---- nature & outdoors -------------------------------------------------------
props.add("tree", (p) => {
  const g = new THREE.Group();
  const bark = std({ color: p.trunkColor ?? "#6a4a30", flatShading: true }), leaf = std({ color: p.leafColor ?? "#4a8a3a", flatShading: true });
  g.add(cyl(0.4, 0.7, p.trunkHeight ?? 5, bark, 0, (p.trunkHeight ?? 5) / 2, 0, 7));
  const leafy = (r: number, x: number, y: number, z: number) => g.add(sh(new THREE.Mesh(new THREE.IcosahedronGeometry(r, 0), leaf)).translateX(x).translateY(y).translateZ(z));
  leafy(2.4, 0, (p.trunkHeight ?? 5) + 1.6, 0);
  leafy(1.7, 1.5, (p.trunkHeight ?? 5) + 0.7, 0.7);
  leafy(1.5, -1.4, (p.trunkHeight ?? 5) + 1.0, -0.5);
  return g;
});

props.add("bush", (p) => {
  const g = new THREE.Group();
  const leaf = std({ color: p.color ?? "#4e8a3e", flatShading: true });
  for (const [r, x, z] of [[1.1, 0, 0], [0.85, 0.9, 0.4], [0.8, -0.8, 0.3]]) g.add(sh(new THREE.Mesh(new THREE.IcosahedronGeometry(r, 0), leaf)).translateX(x).translateY(r * 0.8).translateZ(z));
  return g;
});

props.add("puddle", (p) => {
  // wet asphalt puddle: flat, dark, glossy — light reads as a reflection on it
  const g = new THREE.Group();
  const R = p.radius ?? 3;
  const wet = std({ color: p.color ?? "#2e3438", roughness: 0.12, metalness: 0.55, transparent: true, opacity: 0.92 });
  const disc = sh(new THREE.Mesh(new THREE.CircleGeometry(R, 26), wet));
  disc.rotation.x = -Math.PI / 2; disc.position.y = 0.045;
  g.add(disc);
  const rim = sh(new THREE.Mesh(new THREE.RingGeometry(R, R + 0.35, 26), std({ color: "#20262a", roughness: 0.5, transparent: true, opacity: 0.55 })));
  rim.rotation.x = -Math.PI / 2; rim.position.y = 0.03;
  g.add(rim);
  return g;
});

// ---- loose objects ------------------------------------------------------------
props.add("crate", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#b08a54" }), edge = std({ color: "#8a6838" });
  const S = p.size ?? 2.6;
  g.add(box(S, S, S, wood, 0, S / 2, 0));
  for (const o of [-1, 1]) { g.add(box(S + 0.12, 0.24, S + 0.12, edge, 0, S * 0.08 + (o > 0 ? S * 0.84 : 0), 0)); g.add(box(0.24, S, S + 0.12, edge, o * S * 0.42, S / 2, 0)); }
  return g;
});

props.add("barrel", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#9a6c3e" }), iron = std({ color: "#3a3a40", roughness: 0.5, metalness: 0.4 });
  const H = p.height ?? 3.6, R = p.radius ?? 1.4;
  g.add(cyl(R * 0.86, R * 0.86, H, wood, 0, H / 2, 0, 12));
  for (const y of [H * 0.16, H / 2, H * 0.84]) g.add(cyl(R * 0.95, R * 0.95, 0.18, iron, 0, y, 0, 12));
  return g;
});

props.add("sack", (p) => {
  const g = new THREE.Group();
  const cloth = std({ color: p.color ?? "#d8c498", flatShading: true });
  const m = sh(new THREE.Mesh(new THREE.IcosahedronGeometry(1.5, 1), cloth));
  m.scale.set(1.25, 0.85, 1); m.position.y = 1.1; g.add(m);
  g.add(cyl(0.28, 0.5, 0.7, cloth, 0, 1.95, 0, 8)); // tied neck
  return g;
});

props.add("bucket", (p) => {
  const g = new THREE.Group();
  const metal = std({ color: p.color ?? "#8e9298", roughness: 0.45, metalness: 0.45 });
  g.add(cyl(1.05, 0.8, 1.5, metal, 0, 0.75, 0, 12));
  g.add(cyl(1.08, 1.08, 0.08, std({ color: "#5a5e64" }), 0, 1.42, 0, 12));
  const handle = sh(new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.06, 6, 14, Math.PI), std({ color: "#3a3e44", metalness: 0.5 })));
  handle.position.y = 1.4; g.add(handle);
  return g;
});

props.add("cart", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#9a7248" }), iron = std({ color: "#3a3a40", metalness: 0.4, roughness: 0.5 });
  g.add(box(6.5, 0.35, 4.2, wood, 0, 2.2, 0));
  for (const [x, z] of [[-3.0, -1.8], [3.0, -1.8], [-3.0, 1.8], [3.0, 1.8]]) g.add(box(0.3, 1.9, 0.3, wood, x, 1.1, z));
  for (const sx of [-1, 1]) { const w = cyl(1.15, 1.15, 0.3, iron, sx * 3.35, 1.15, 0, 14); w.rotation.z = Math.PI / 2; w.rotation.y = Math.PI / 2; g.add(w); }
  g.add(box(0.2, 0.2, 3.4, wood, 0, 2.0, 3.4).rotateX(-10 * d2r)); // handle shaft
  return g;
});

props.add("rubble", (p) => {
  // a few scattered bricks/stones — instantly makes ground look lived-in
  const g = new THREE.Group();
  const brick = std({ color: p.color ?? "#a45c3c", flatShading: true });
  for (let i = 0; i < (p.count ?? 7); i++) {
    const b = box(0.9 + (i % 3) * 0.3, 0.4, 0.55, brick, (Math.sin(i * 12.9) * 2.4), 0.2, (Math.cos(i * 7.1) * 1.8));
    b.rotation.y = i * 1.3; b.rotation.z = (i % 2 ? 4 : -3) * d2r;
    g.add(b);
  }
  return g;
});

// ---- held props (actor "prop" field) ----------------------------------------
const held = (id: string, fn: (color?: string) => THREE.Group) => handProps.add(id, fn);

held("spear", (color) => {
  const g = new THREE.Group();
  const wood = std({ color: "#6a4a32", roughness: 0.8 });
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 9, 8), wood);
  pole.position.y = 2.5;
  const tip = sh(new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.9, 6), std({ color: "#2a2422", roughness: 0.5 })));
  tip.position.y = 7.45;
  const flag = new THREE.Mesh(new THREE.BoxGeometry(0.45, 1.2, 0.05), std({ color: color ?? "#c8201c", roughness: 0.8 }));
  flag.position.set(-0.38, 5.4, 0);
  g.add(pole, tip, flag);
  g.traverse((o) => { o.castShadow = true; });
  g.position.set(-0.05, 0, 0.66); // measured on f01779: beside the arm, in front of it
  return g;
});

held("crowbar", (color) => {
  // bent steel bar, held flat across the hand; ~2.6 studs long
  const g = new THREE.Group();
  const steel = std({ color: color ?? "#7a3030", roughness: 0.35, metalness: 0.6 });
  const bar = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 2.4, 8), steel));
  bar.rotation.z = Math.PI / 2; bar.position.set(0.2, -0.2, 0);
  const claw = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.7, 8), steel));
  claw.position.set(-1.3, 0.05, 0); claw.rotation.z = Math.PI / 2 - 0.85;
  const foot = sh(new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.3, 0.34), steel));
  foot.position.set(1.38, -0.28, 0);
  g.add(bar, claw, foot);
  return g;
});

held("broom", () => {
  const g = new THREE.Group();
  const wood = std({ color: "#8a6a44" }), straw = std({ color: "#d8b46a", flatShading: true });
  const stick = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 4.4, 7), wood);
  stick.position.y = 1.6; g.add(stick);
  const head = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.6, 1.1, 8), straw));
  head.position.y = -1.1; g.add(head);
  g.rotation.x = -12 * d2r;
  return g;
});

held("bucket", (color) => {
  const g = new THREE.Group();
  const metal = std({ color: color ?? "#8e9298", roughness: 0.45, metalness: 0.45 });
  const b = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.55, 1.1, 12), metal));
  b.position.y = -0.55; g.add(b);
  const handle = sh(new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.05, 6, 14, Math.PI), std({ color: "#3a3e44" })));
  handle.position.y = -0.02; g.add(handle);
  return g;
});

held("tray", (color) => {
  const g = new THREE.Group();
  const metal = std({ color: color ?? "#c8c0b0", roughness: 0.3, metalness: 0.55 });
  const t = sh(new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.0, 0.12, 14), metal));
  t.position.y = -0.35; g.add(t);
  for (let i = 0; i < 3; i++) {
    const a = (i * 2 * Math.PI) / 3;
    const loaf = sh(new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.3, 0.45), std({ color: "#c89040" })));
    loaf.position.set(Math.cos(a) * 0.5, -0.16, Math.sin(a) * 0.5); loaf.rotation.y = a;
    g.add(loaf);
  }
  return g;
});

held("spatula", (color) => {
  const g = new THREE.Group();
  const wood = std({ color: color ?? "#8a5a34" });
  const stick = sh(new THREE.Mesh(new THREE.BoxGeometry(0.16, 1.3, 0.1), wood));
  stick.position.y = -0.5; g.add(stick);
  const blade = sh(new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.7, 0.08), std({ color: "#9aa0a8", metalness: 0.5, roughness: 0.4 })));
  blade.position.y = -1.45; g.add(blade);
  return g;
});

held("torch", (color) => {
  const g = new THREE.Group();
  const wood = std({ color: "#5a4028" });
  const stick = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.13, 2.6, 7), wood);
  stick.position.y = -0.6; g.add(stick);
  const clothW = sh(new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.22, 0.5, 8), std({ color: color ?? "#d8b060" })));
  clothW.position.y = 0.85; g.add(clothW);
  return g; // pair with the "flame" vfx positioned at the torch head when it must burn
});

held("bread", (color) => {
  const g = new THREE.Group();
  const loaf = sh(new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.45, 0.55), std({ color: color ?? "#c89040", flatShading: true })));
  loaf.position.y = -0.4; loaf.rotation.y = 0.6; g.add(loaf);
  return g;
});

// ---- movie-set dressing pack (reusable, grounded at y = 0) -------------------
props.add("mailbox", (p) => {
  const g = new THREE.Group();
  const post = std({ color: p.postColor ?? "#4a3a2a" });
  const body = std({ color: p.color ?? "#c83830", roughness: 0.45, metalness: 0.25 });
  g.add(box(0.32, 3.2, 0.32, post, 0, 1.6, 0));
  g.add(box(1.5, 1.0, 2.0, body, 0, 3.55, 0.1));
  g.add(box(0.12, 0.65, 0.35, std({ color: "#e8b400" }), 0.82, 3.7, 0.2)); // flag
  return g;
});

props.add("trashCan", (p) => {
  const g = new THREE.Group();
  const metal = std({ color: p.color ?? "#586068", roughness: 0.42, metalness: 0.5 });
  g.add(cyl(1.05, 0.88, 2.6, metal, 0, 1.3, 0, 12));
  g.add(cyl(1.12, 1.12, 0.22, std({ color: "#42484e", roughness: 0.4, metalness: 0.55 }), 0, 2.71, 0, 12));
  g.add(box(0.55, 0.18, 0.16, std({ color: "#2d3136", metalness: 0.6 }), 0, 2.88, 0));
  return g;
});

props.add("fireHydrant", (p) => {
  const g = new THREE.Group();
  const red = std({ color: p.color ?? "#d02820", roughness: 0.38, metalness: 0.25 });
  g.add(cyl(0.62, 0.72, 0.35, red, 0, 0.175, 0, 10));
  g.add(cyl(0.46, 0.5, 1.85, red, 0, 1.25, 0, 10));
  g.add(cyl(0.56, 0.56, 0.25, red, 0, 2.25, 0, 10));
  g.add(cyl(0.18, 0.18, 0.6, red, 0, 2.55, 0, 8));
  for (const sx of [-1, 1]) {
    const cap = cyl(0.2, 0.2, 0.35, std({ color: "#b82018", metalness: 0.3 }), sx * 0.55, 1.55, 0, 8);
    cap.rotation.z = Math.PI / 2;
    g.add(cap);
  }
  return g;
});

props.add("flowerPot", (p) => {
  const g = new THREE.Group();
  const clay = std({ color: p.potColor ?? "#b85a38", roughness: 0.75 });
  const leaf = std({ color: p.leafColor ?? "#428a38", flatShading: true });
  const bloom = std({ color: p.color ?? "#f0c420" });
  g.add(cyl(0.85, 0.58, 1.2, clay, 0, 0.6, 0, 10));
  g.add(cyl(0.76, 0.76, 0.12, std({ color: "#4a3222" }), 0, 1.18, 0, 10));
  for (const [x, z, h] of [[-0.28, -0.15, 0.9], [0.26, 0.1, 1.15], [0, -0.25, 0.75]] as const) {
    g.add(cyl(0.06, 0.08, h, leaf, x, 1.2 + h / 2, z, 6));
    g.add(sh(new THREE.Mesh(new THREE.IcosahedronGeometry(0.28, 0), bloom)).translateX(x).translateY(1.25 + h).translateZ(z));
  }
  return g;
});

props.add("trafficCone", (p) => {
  const g = new THREE.Group();
  const orange = std({ color: p.color ?? "#f06818", roughness: 0.45 });
  g.add(box(1.5, 0.18, 1.5, std({ color: "#28282c" }), 0, 0.09, 0));
  g.add(cyl(0.18, 0.58, 2.0, orange, 0, 1.18, 0, 10));
  g.add(cyl(0.32, 0.4, 0.3, std({ color: "#f4f4f0" }), 0, 1.35, 0, 10));
  return g;
});

props.add("fountain", (p) => {
  const g = new THREE.Group();
  const stone = std({ color: p.color ?? "#a8a49c", flatShading: true });
  const water = std({ color: "#4aa8d8", roughness: 0.12, metalness: 0.25, transparent: true, opacity: 0.86 });
  const R = p.radius ?? 4.2;
  g.add(cyl(R, R + 0.2, 1.3, stone, 0, 0.65, 0, 18));
  g.add(cyl(R - 0.38, R - 0.38, 0.18, water, 0, 1.28, 0, 18));
  g.add(cyl(0.85, 1.15, 2.6, stone, 0, 2.0, 0, 12));
  g.add(cyl(1.8, 0.6, 0.45, stone, 0, 3.4, 0, 14));
  g.add(cyl(1.55, 1.55, 0.12, water, 0, 3.6, 0, 14));
  g.add(cyl(0.35, 0.45, 1.1, stone, 0, 4.15, 0, 10));
  return g;
});

props.add("statue", (p) => {
  const g = new THREE.Group();
  const stone = std({ color: p.color ?? "#b8b4aa", flatShading: true, roughness: 0.65 });
  g.add(box(2.8, 2.2, 2.8, stone, 0, 1.1, 0));
  g.add(box(3.2, 0.35, 3.2, stone, 0, 2.35, 0));
  g.add(box(1.5, 2.0, 0.9, stone, 0, 3.55, 0)); // torso
  g.add(sh(new THREE.Mesh(new THREE.SphereGeometry(0.58, 12, 10), stone)).translateY(5.15)); // head
  return g;
});

props.add("bookshelf", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#7a5434" });
  const W = p.width ?? 6, H = p.height ?? 7.2, D = 1.6;
  g.add(box(W, H, 0.25, wood, 0, H / 2, -D / 2 + 0.12));
  for (const sx of [-1, 1]) g.add(box(0.28, H, D, wood, sx * (W / 2 - 0.14), H / 2, 0));
  const bookColors = ["#c83830", "#3868a8", "#3e8848", "#d8a028", "#784898"];
  for (let i = 0; i < 4; i++) {
    const y = 0.25 + i * (H / 4);
    g.add(box(W, 0.24, D, wood, 0, y, 0));
    if (i < 3) {
      for (let b = 0; b < 7; b++) {
        const bh = 1.0 + ((i * 5 + b * 3) % 3) * 0.22;
        g.add(box(0.55, bh, 1.0, std({ color: bookColors[(i + b) % bookColors.length] }), -W / 2 + 0.7 + b * ((W - 1.4) / 6), y + 0.12 + bh / 2, 0.05));
      }
    }
  }
  g.add(box(W, 0.28, D, wood, 0, H, 0));
  return g;
});

props.add("bed", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.frameColor ?? "#6e4c30" });
  const sheet = std({ color: p.color ?? "#d84c44" });
  const W = p.width ?? 4.8, L = p.length ?? 7.6;
  g.add(box(W, 1.1, L, wood, 0, 0.55, 0));
  g.add(box(W - 0.25, 0.55, L - 0.25, std({ color: "#f2eee6" }), 0, 1.35, 0));
  g.add(box(W - 0.18, 0.42, L * 0.68, sheet, 0, 1.48, L * 0.14));
  g.add(box(W * 0.65, 0.42, 1.35, std({ color: "#f6f2ea" }), 0, 1.78, -L / 2 + 1.05)); // pillow
  g.add(box(W + 0.15, 2.8, 0.35, wood, 0, 1.4, -L / 2 - 0.1)); // headboard
  return g;
});

props.add("desk", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#9a7248" });
  const L = p.length ?? 6.2, W = p.width ?? 3.0, H = p.height ?? 3.0;
  g.add(box(L, 0.26, W, wood, 0, H, 0));
  for (const sx of [-1, 1]) g.add(box(0.32, H, W - 0.3, wood, sx * (L / 2 - 0.3), H / 2, 0));
  g.add(box(1.6, 0.12, 1.1, std({ color: "#282c32", roughness: 0.35 }), 0, H + 0.19, -0.35)); // laptop base
  g.add(box(1.6, 1.0, 0.1, std({ color: "#343c46", emissive: "#5890c8", emissiveIntensity: 0.35 }), 0, H + 0.72, -0.88).rotateX(-12 * d2r));
  return g;
});

props.add("tvStand", (p) => {
  const g = new THREE.Group();
  const wood = std({ color: p.color ?? "#4a3e36" });
  g.add(box(6.4, 1.8, 2.0, wood, 0, 0.9, 0));
  g.add(box(4.8, 2.8, 0.22, std({ color: "#1c2026", emissive: p.screenColor ?? "#263a52", emissiveIntensity: 0.45 }), 0, 3.35, 0));
  g.add(box(0.8, 0.28, 0.6, std({ color: "#181a1e" }), 0, 1.94, 0));
  return g;
});

/** Shift an object vertically so its world bounding-box bottom rests cleanly at `targetY` (zero floating objects). */
export const groundToY = (obj: THREE.Object3D, targetY = 0) => {
  obj.updateMatrixWorld(true);
  const b = new THREE.Box3().setFromObject(obj);
  if (Number.isFinite(b.min.y)) obj.position.y += targetY - b.min.y;
};

import { hasRegisteredProp, buildProp } from "./registry";

/** place a shot's "props" list into the scene; per-prop params ride through passthrough */
export const placeProps = (scene: THREE.Scene, list: { prop: string; at: [number, number]; y?: number; yaw?: number; scale?: number }[] | undefined) => {
  for (const q of list ?? []) {
    const g = hasRegisteredProp(q.prop)
      ? buildProp(q.prop, q as Record<string, any>)
      : props.get(q.prop)(q as Record<string, any>);
    g.position.set(q.at[0], 0, q.at[1]);
    g.rotation.y = THREE.MathUtils.degToRad(q.yaw ?? 0);
    if (q.scale && q.scale !== 1) g.scale.setScalar(q.scale);
    g.traverse((o) => { if ((o as THREE.Mesh).isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    groundToY(g, q.y ?? 0);
    scene.add(g);
  }
};
