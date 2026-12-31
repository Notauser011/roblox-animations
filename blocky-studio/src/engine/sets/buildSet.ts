// Movie-Set Architecture Builder — turns every location into a complete, enclosed 3D movie set
// instead of isolated props in a void. Supports indoor room shells (with automatic camera-side
// wall cutaway), outdoor street/courtyard shells, and a glossy PMREM + key/rim lighting rig.
import * as THREE from "three";
import { buildProp } from "../props/registry";
import { resolveMounts, type HandResolver, type MountRule, type RoomBounds, type WallSide } from "../layout/grounding";

export type SetKind = "indoor" | "outdoor";

export interface SetObjectSpec {
  id: string;
  prop: string;
  params?: Record<string, any>;
  mount: MountRule;
  allowFloating?: boolean;
}

export interface SetPreset {
  id: string;
  kind: SetKind;
  bounds: RoomBounds;
  palette: {
    floor: string;
    wall?: string;
    trim?: string;
    ceiling?: string;
    sky?: string;
    road?: string;
    sidewalk?: string;
  };
  lighting?: {
    keyColor?: string;
    keyIntensity?: number;
    rimColor?: string;
    rimIntensity?: number;
    hemiSky?: string;
    hemiGround?: string;
    hemiIntensity?: number;
    exposure?: number;
  };
  objects: SetObjectSpec[];
}

export interface BuiltMovieSet {
  root: THREE.Group;
  walls: Record<WallSide, THREE.Object3D>;
  bounds: RoomBounds;
  updateCameraCutaway: (cameraPos: THREE.Vector3) => void;
}

const std = (color: string, roughness = 0.82, metalness = 0.02) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

/** Lightweight procedural studio/sky PMREM environment so glossy avatars & glass catch warm highlights. */
export function applyGlossyLightingRig(
  scene: THREE.Scene,
  renderer: THREE.WebGLRenderer | null,
  cfg: SetPreset["lighting"] = {},
): THREE.Group {
  const rig = new THREE.Group();
  rig.name = "glossy_lighting_rig";

  // Procedural sky/studio dome PMREM if renderer is available
  if (renderer) {
    const envScene = new THREE.Scene();
    envScene.background = new THREE.Color("#dce8f8");
    const sunPatch = new THREE.Mesh(
      new THREE.SphereGeometry(2, 12, 10),
      new THREE.MeshBasicMaterial({ color: "#fff6dc" }),
    );
    sunPatch.position.set(8, 12, 6);
    envScene.add(sunPatch);
    const coolBounce = new THREE.Mesh(
      new THREE.PlaneGeometry(30, 30),
      new THREE.MeshBasicMaterial({ color: "#8fb4e8", side: THREE.DoubleSide }),
    );
    coolBounce.position.set(-10, 4, -8);
    coolBounce.lookAt(0, 0, 0);
    envScene.add(coolBounce);

    const pmrem = new THREE.PMREMGenerator(renderer);
    scene.environment = pmrem.fromScene(envScene, 0.04).texture;
    pmrem.dispose();
  }

  // Soft hemisphere fill
  rig.add(
    new THREE.HemisphereLight(
      cfg.hemiSky ?? "#dceaff",
      cfg.hemiGround ?? "#6a5c50",
      cfg.hemiIntensity ?? 0.95,
    ),
  );

  // Warm sunlight key with soft shadows
  const key = new THREE.DirectionalLight(cfg.keyColor ?? "#fff2d8", cfg.keyIntensity ?? 2.6);
  key.position.set(14, 22, 16);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -24, right: 24, top: 24, bottom: -24, near: 1, far: 80 });
  key.shadow.bias = -0.0004;
  key.shadow.normalBias = 0.025;
  rig.add(key);

  // Cool rim light to separate glossy silhouettes
  const rim = new THREE.DirectionalLight(cfg.rimColor ?? "#9cc4ff", cfg.rimIntensity ?? 0.85);
  rim.position.set(-16, 12, -14);
  rig.add(rim);

  scene.add(rig);
  return rig;
}

/** Build an enclosed indoor room shell with floor, 4 walls, baseboards, and ceiling. */
function buildIndoorShell(preset: SetPreset, root: THREE.Group): Record<WallSide, THREE.Object3D> {
  const { width: W, depth: D, height: H } = preset.bounds;
  const floorY = preset.bounds.floorY ?? 0;
  const t = 0.4; // wall thickness

  // Textured floor slab
  const floor = new THREE.Mesh(new THREE.BoxGeometry(W + t * 2, 0.4, D + t * 2), std(preset.palette.floor, 0.68));
  floor.position.set(0, floorY - 0.2, 0);
  floor.receiveShadow = true;
  root.add(floor);

  const wallMat = std(preset.palette.wall ?? "#ece6da", 0.84);
  const trimMat = std(preset.palette.trim ?? "#7c5c3c", 0.62);

  const makeWall = (side: WallSide): THREE.Group => {
    const wg = new THREE.Group();
    wg.name = `wall_${side}`;
    const isNS = side === "north" || side === "south";
    const span = isNS ? W : D;
    const panel = new THREE.Mesh(new THREE.BoxGeometry(span, H, t), wallMat);
    panel.position.y = floorY + H / 2;
    panel.receiveShadow = true;
    panel.castShadow = true;
    wg.add(panel);

    // Baseboard trim
    const base = new THREE.Mesh(new THREE.BoxGeometry(span, 0.55, t + 0.14), trimMat);
    base.position.y = floorY + 0.275;
    wg.add(base);

    // Crown molding
    const crown = new THREE.Mesh(new THREE.BoxGeometry(span, 0.3, t + 0.12), trimMat);
    crown.position.y = floorY + H - 0.15;
    wg.add(crown);

    if (side === "north") wg.position.set(0, 0, -D / 2 - t / 2);
    if (side === "south") { wg.position.set(0, 0, D / 2 + t / 2); wg.rotation.y = Math.PI; }
    if (side === "west") { wg.position.set(-W / 2 - t / 2, 0, 0); wg.rotation.y = Math.PI / 2; }
    if (side === "east") { wg.position.set(W / 2 + t / 2, 0, 0); wg.rotation.y = -Math.PI / 2; }
    root.add(wg);
    return wg;
  };

  const walls: Record<WallSide, THREE.Object3D> = {
    north: makeWall("north"),
    south: makeWall("south"),
    east: makeWall("east"),
    west: makeWall("west"),
  };

  // Ceiling slab
  const ceil = new THREE.Mesh(new THREE.BoxGeometry(W + t * 2, 0.35, D + t * 2), std(preset.palette.ceiling ?? "#f6f4ee", 0.9));
  ceil.position.set(0, floorY + H + 0.175, 0);
  root.add(ceil);

  return walls;
}

/** Build an outdoor street / courtyard shell with road, raised curbs, sidewalks, and sky dome. */
function buildOutdoorShell(preset: SetPreset, root: THREE.Group): Record<WallSide, THREE.Object3D> {
  const { width: W, depth: D } = preset.bounds;
  const floorY = preset.bounds.floorY ?? 0;

  // Ground plane
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(W * 4, D * 4), std(preset.palette.floor, 0.9));
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = floorY - 0.02;
  ground.receiveShadow = true;
  root.add(ground);

  // Road strip
  const road = new THREE.Mesh(new THREE.BoxGeometry(W * 2.5, 0.12, D * 0.42), std(preset.palette.road ?? "#3e4248", 0.86));
  road.position.set(0, floorY - 0.06, 0);
  road.receiveShadow = true;
  root.add(road);

  // Raised sidewalks with curbs
  const walkMat = std(preset.palette.sidewalk ?? "#c2beb6", 0.82);
  for (const sz of [-1, 1]) {
    const sw = new THREE.Mesh(new THREE.BoxGeometry(W * 2.5, 0.28, D * 0.26), walkMat);
    sw.position.set(0, floorY + 0.02, sz * (D * 0.34));
    sw.receiveShadow = true;
    root.add(sw);
  }

  // Background building facade silhouettes on north edge
  const facadeGroup = new THREE.Group();
  const colors = ["#c8a47c", "#b88a72", "#9ca8b8", "#c2b698"];
  for (let i = -2; i <= 2; i++) {
    const bh = 12 + Math.abs(i * 3);
    const b = new THREE.Mesh(new THREE.BoxGeometry(10, bh, 6), std(colors[(i + 4) % colors.length], 0.85));
    b.position.set(i * 11.5, floorY + bh / 2, -D * 0.65);
    b.castShadow = true;
    b.receiveShadow = true;
    facadeGroup.add(b);
  }
  root.add(facadeGroup);

  const empty = () => new THREE.Group();
  return { north: facadeGroup, south: empty(), east: empty(), west: empty() };
}

/** Build a complete movie set from a preset with Box3-grounded objects and glossy lighting. */
export function buildMovieSet(
  scene: THREE.Scene,
  preset: SetPreset,
  renderer: THREE.WebGLRenderer | null = null,
  hands?: HandResolver,
): BuiltMovieSet {
  const root = new THREE.Group();
  root.name = `set_${preset.id}`;
  scene.add(root);

  scene.background = new THREE.Color(preset.palette.sky ?? "#b8d6f4");
  applyGlossyLightingRig(scene, renderer, preset.lighting);

  const walls = preset.kind === "indoor" ? buildIndoorShell(preset, root) : buildOutdoorShell(preset, root);

  // Build and resolve every object in dependency order (zero floating props)
  const placeables = preset.objects.map((o) => ({
    id: o.id,
    object: buildProp(o.prop, o.params),
    mount: o.mount,
    allowFloating: o.allowFloating,
  }));
  resolveMounts(placeables, scene, preset.bounds, hands);

  const updateCameraCutaway = (cameraPos: THREE.Vector3) => {
    if (preset.kind !== "indoor") return;
    const hw = preset.bounds.width / 2;
    const hd = preset.bounds.depth / 2;
    walls.south.visible = cameraPos.z < hd + 0.5;
    walls.north.visible = cameraPos.z > -hd - 0.5;
    walls.east.visible = cameraPos.x < hw + 0.5;
    walls.west.visible = cameraPos.x > -hw - 0.5;
  };

  return { root, walls, bounds: preset.bounds, updateCameraCutaway };
}
