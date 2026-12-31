// Central Persistent Prop Registry — supports BOTH:
//   1. Multi-part procedural Three.js builders saved under src/engine/props/<category>/<name>.ts
//   2. External .glb models automatically loaded from public/models/<name>.glb (normalized via Box3)
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { buildWoodenTable } from "./furniture/wooden_table";
import { buildStudentDesk } from "./furniture/student_desk";
import { buildChair } from "./furniture/chair";
import { buildBookshelfWithBooks } from "./furniture/bookshelf_with_books";
import { buildBlackboardWithTray } from "./wall/blackboard_with_tray";
import { buildWallClock } from "./wall/wall_clock";
import { buildPosterFrame } from "./wall/poster_frame";
import { buildWindowFrame } from "./architecture/window_frame";
import { buildDoorFrame } from "./architecture/door_frame";
import { buildGlassJarWithLid } from "./dressing/glass_jar_with_lid";
import { buildPottedPlant } from "./dressing/potted_plant";
import { buildCeilingLamp } from "./lighting/ceiling_lamp";
import { buildGoldenCheeseSlice } from "./dressing/golden_cheese_slice";
import { buildRedApple } from "./dressing/red_apple";
import { buildStackOfTestPapers } from "./dressing/stack_of_test_papers";

export type PropFactory = (params?: Record<string, any>) => THREE.Group;

const proceduralBuilders = new Map<string, PropFactory>([
  ["wooden_table", buildWoodenTable],
  ["student_desk", buildStudentDesk],
  ["chair", buildChair],
  ["bookshelf_with_books", buildBookshelfWithBooks],
  ["blackboard_with_tray", buildBlackboardWithTray],
  ["wall_clock", buildWallClock],
  ["poster_frame", buildPosterFrame],
  ["window_frame", buildWindowFrame],
  ["door_frame", buildDoorFrame],
  ["glass_jar_with_lid", buildGlassJarWithLid],
  ["potted_plant", buildPottedPlant],
  ["ceiling_lamp", buildCeilingLamp],
  ["golden_cheese_slice", buildGoldenCheeseSlice],
  ["red_apple", buildRedApple],
  ["stack_of_test_papers", buildStackOfTestPapers],
]);

export function listRegisteredProps(): string[] {
  return Array.from(proceduralBuilders.keys());
}

export function hasRegisteredProp(id: string): boolean {
  return proceduralBuilders.has(id);
}

export function registerProp(id: string, factory: PropFactory): void {
  proceduralBuilders.set(id, factory);
}

/** Build a procedural prop synchronously (throws clearly on unknown ID). */
export function buildProp(id: string, params?: Record<string, any>): THREE.Group {
  const fn = proceduralBuilders.get(id);
  if (!fn) {
    throw new Error(`Unknown prop "${id}". Registered: ${listRegisteredProps().join(", ")}`);
  }
  const g = fn(params);
  g.name = id;
  g.traverse((o) => {
    if ((o as THREE.Mesh).isMesh) {
      o.castShadow = true;
      o.receiveShadow = true;
    }
  });
  return g;
}

/**
 * Load a prop asynchronously: prefers `public/models/<id>.glb` if it exists (normalized to targetSize via Box3),
 * otherwise falls back to the procedural builder.
 */
export async function loadProp(
  id: string,
  params?: Record<string, any>,
  targetHeight?: number,
): Promise<THREE.Group> {
  const loader = new GLTFLoader();
  try {
    const gltf = await loader.loadAsync(`/models/${id}.glb`);
    const root = new THREE.Group();
    root.name = id;
    root.add(gltf.scene);
    if (targetHeight && targetHeight > 0) {
      root.updateMatrixWorld(true);
      const box = new THREE.Box3().setFromObject(root, true);
      const size = box.getSize(new THREE.Vector3());
      if (size.y > 0.001) root.scale.setScalar(targetHeight / size.y);
    }
    root.traverse((o) => {
      if ((o as THREE.Mesh).isMesh) {
        o.castShadow = true;
        o.receiveShadow = true;
      }
    });
    return root;
  } catch {
    return buildProp(id, params);
  }
}
