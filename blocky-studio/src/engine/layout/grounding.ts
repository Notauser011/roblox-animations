// Declarative Grounding & Mounting Engine — Box3-based placement that eliminates guessed Y-coordinates
// and floating props. Resolve mounts in dependency order:
//   1. Architecture Shell
//   2. Floor / Wall / Ceiling Furniture
//   3. Surface Props (snapped flush onto target.max.y and clamped inside target's XZ footprint)
//   4. Held Props (attached directly to a character's hand pivot)
import * as THREE from "three";

export type WallSide = "north" | "south" | "east" | "west";

export type MountRule =
  | { type: "floor"; x: number; z: number; rotY?: number }
  | { type: "on_surface"; target: string; offsetX?: number; offsetZ?: number; rotY?: number }
  | { type: "wall"; wall: WallSide; offsetAlongWall: number; heightY: number }
  | { type: "ceiling"; x: number; z: number; rotY?: number }
  | { type: "held"; character: string; hand: "left" | "right" };

export interface RoomBounds {
  width: number;
  depth: number;
  height: number;
  floorY?: number;
  ceilingY?: number;
}

export interface PlaceableEntry {
  id: string;
  object: THREE.Object3D;
  mount?: MountRule;
  allowFloating?: boolean;
}

export interface HandResolver {
  getHandPivot(characterId: string, hand: "left" | "right"): THREE.Object3D | null;
}

const d2r = Math.PI / 180;

/** Compute the world-space Box3 of an object accurately. */
export function computeWorldBox(obj: THREE.Object3D): THREE.Box3 {
  obj.updateMatrixWorld(true);
  return new THREE.Box3().setFromObject(obj, true);
}

/** Shift `obj.position.y` so its world bounding-box bottom rests flush at `floorY`. */
export function groundToFloor(obj: THREE.Object3D, floorY = 0): THREE.Box3 {
  const box = computeWorldBox(obj);
  if (Number.isFinite(box.min.y)) {
    obj.position.y += floorY - box.min.y;
    obj.updateMatrixWorld(true);
  }
  return computeWorldBox(obj);
}

/** Snap `obj` flush onto the top surface of `target`, clamping (x, z) inside target's XZ footprint. */
export function mountOnSurface(
  obj: THREE.Object3D,
  target: THREE.Object3D,
  offsetX = 0,
  offsetZ = 0,
  rotY = 0,
): THREE.Box3 {
  obj.rotation.y = rotY * d2r;
  const targetBox = computeWorldBox(target);
  const targetCenter = targetBox.getCenter(new THREE.Vector3());
  const objBox = computeWorldBox(obj);
  const objSize = objBox.getSize(new THREE.Vector3());

  const halfTX = Math.max(0, (targetBox.max.x - targetBox.min.x) / 2 - objSize.x / 2);
  const halfTZ = Math.max(0, (targetBox.max.z - targetBox.min.z) / 2 - objSize.z / 2);

  const clampedX = Math.max(-halfTX, Math.min(halfTX, offsetX));
  const clampedZ = Math.max(-halfTZ, Math.min(halfTZ, offsetZ));

  obj.position.set(targetCenter.x + clampedX, obj.position.y, targetCenter.z + clampedZ);
  const alignedBox = computeWorldBox(obj);
  if (Number.isFinite(alignedBox.min.y) && Number.isFinite(targetBox.max.y)) {
    obj.position.y += targetBox.max.y - alignedBox.min.y;
    obj.updateMatrixWorld(true);
  }
  return computeWorldBox(obj);
}

/** Snap a wall-mounted object flush against the inner face of a room wall, facing inward. */
export function mountOnWall(
  obj: THREE.Object3D,
  bounds: RoomBounds,
  wall: WallSide,
  offsetAlongWall: number,
  heightY: number,
): THREE.Box3 {
  const halfW = bounds.width / 2;
  const halfD = bounds.depth / 2;

  // Rotate so local +Z faces inward into the room.
  switch (wall) {
    case "north": // wall at -Z, faces +Z
      obj.rotation.y = 0;
      break;
    case "south": // wall at +Z, faces -Z
      obj.rotation.y = Math.PI;
      break;
    case "west": // wall at -X, faces +X
      obj.rotation.y = Math.PI / 2;
      break;
    case "east": // wall at +X, faces -X
      obj.rotation.y = -Math.PI / 2;
      break;
  }

  obj.position.set(0, heightY, 0);
  const box = computeWorldBox(obj);
  const size = box.getSize(new THREE.Vector3());

  switch (wall) {
    case "north": {
      const x = Math.max(-halfW + size.x / 2, Math.min(halfW - size.x / 2, offsetAlongWall));
      obj.position.set(x, heightY, -halfD + size.z / 2);
      break;
    }
    case "south": {
      const x = Math.max(-halfW + size.x / 2, Math.min(halfW - size.x / 2, offsetAlongWall));
      obj.position.set(x, heightY, halfD - size.z / 2);
      break;
    }
    case "west": {
      const z = Math.max(-halfD + size.z / 2, Math.min(halfD - size.z / 2, offsetAlongWall));
      obj.position.set(-halfW + size.x / 2, heightY, z);
      break;
    }
    case "east": {
      const z = Math.max(-halfD + size.z / 2, Math.min(halfD - size.z / 2, offsetAlongWall));
      obj.position.set(halfW - size.x / 2, heightY, z);
      break;
    }
  }

  // Align vertical center to requested heightY (never below floorY).
  const floorY = bounds.floorY ?? 0;
  const shifted = computeWorldBox(obj);
  if (shifted.min.y < floorY) {
    obj.position.y += floorY - shifted.min.y;
  }
  obj.updateMatrixWorld(true);
  return computeWorldBox(obj);
}

/** Snap a ceiling-mounted object (lamp, fan) so its bbox.max.y === ceilingY. */
export function mountOnCeiling(
  obj: THREE.Object3D,
  ceilingY: number,
  x: number,
  z: number,
  rotY = 0,
): THREE.Box3 {
  obj.rotation.y = rotY * d2r;
  obj.position.set(x, ceilingY, z);
  const box = computeWorldBox(obj);
  if (Number.isFinite(box.max.y)) {
    obj.position.y += ceilingY - box.max.y;
    obj.updateMatrixWorld(true);
  }
  return computeWorldBox(obj);
}

/**
 * Resolve all mounts in strict dependency order:
 *   1. floor / wall / ceiling
 *   2. on_surface (iteratively handles stacked surfaces up to max passes)
 *   3. held (attached directly to character hand pivot)
 */
export function resolveMounts(
  entries: PlaceableEntry[],
  scene: THREE.Scene,
  bounds: RoomBounds,
  hands?: HandResolver,
): Map<string, THREE.Box3> {
  const byId = new Map<string, THREE.Object3D>();
  const boxes = new Map<string, THREE.Box3>();
  const floorY = bounds.floorY ?? 0;
  const ceilingY = bounds.ceilingY ?? bounds.height;

  // Pass 1: floor, wall, ceiling (and explicit allowFloating)
  const surfaceQueue: PlaceableEntry[] = [];
  const heldQueue: PlaceableEntry[] = [];

  for (const e of entries) {
    if (!e.mount) {
      if (e.allowFloating) {
        scene.add(e.object);
        byId.set(e.id, e.object);
        boxes.set(e.id, computeWorldBox(e.object));
        continue;
      }
      // Safe fallback: ground to floor at current XZ
      scene.add(e.object);
      boxes.set(e.id, groundToFloor(e.object, floorY));
      byId.set(e.id, e.object);
      continue;
    }

    if (e.mount.type === "floor") {
      e.object.position.set(e.mount.x, floorY, e.mount.z);
      e.object.rotation.y = (e.mount.rotY ?? 0) * d2r;
      scene.add(e.object);
      boxes.set(e.id, groundToFloor(e.object, floorY));
      byId.set(e.id, e.object);
    } else if (e.mount.type === "wall") {
      scene.add(e.object);
      boxes.set(e.id, mountOnWall(e.object, bounds, e.mount.wall, e.mount.offsetAlongWall, e.mount.heightY));
      byId.set(e.id, e.object);
    } else if (e.mount.type === "ceiling") {
      scene.add(e.object);
      boxes.set(e.id, mountOnCeiling(e.object, ceilingY, e.mount.x, e.mount.z, e.mount.rotY ?? 0));
      byId.set(e.id, e.object);
    } else if (e.mount.type === "on_surface") {
      surfaceQueue.push(e);
    } else if (e.mount.type === "held") {
      heldQueue.push(e);
    }
  }

  // Pass 2: on_surface (up to 4 passes for stacked props)
  let remaining = surfaceQueue;
  for (let pass = 0; pass < 4 && remaining.length > 0; pass++) {
    const next: PlaceableEntry[] = [];
    for (const e of remaining) {
      const m = e.mount as Extract<MountRule, { type: "on_surface" }>;
      const target = byId.get(m.target);
      if (!target) {
        next.push(e);
        continue;
      }
      scene.add(e.object);
      boxes.set(e.id, mountOnSurface(e.object, target, m.offsetX ?? 0, m.offsetZ ?? 0, m.rotY ?? 0));
      byId.set(e.id, e.object);
    }
    if (next.length === remaining.length) break;
    remaining = next;
  }
  for (const e of remaining) {
    // Missing target fallback — keep grounded rather than silently floating
    scene.add(e.object);
    boxes.set(e.id, groundToFloor(e.object, floorY));
    byId.set(e.id, e.object);
  }

  // Pass 3: held props
  for (const e of heldQueue) {
    const m = e.mount as Extract<MountRule, { type: "held" }>;
    const pivot = hands?.getHandPivot(m.character, m.hand) ?? null;
    if (pivot) {
      pivot.add(e.object);
      byId.set(e.id, e.object);
      boxes.set(e.id, computeWorldBox(e.object));
    } else {
      scene.add(e.object);
      boxes.set(e.id, groundToFloor(e.object, floorY));
      byId.set(e.id, e.object);
    }
  }

  return boxes;
}
