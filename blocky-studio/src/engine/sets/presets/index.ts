// Reusable Movie-Set Presets — starter library. Save new custom room/street layouts here so
// future Shorts can reuse complete production sets immediately.
import type { SetPreset } from "../buildSet";

export const CLASSROOM_PRESET: SetPreset = {
  id: "classroom",
  kind: "indoor",
  bounds: { width: 26, depth: 20, height: 11, floorY: 0 },
  palette: {
    floor: "#c6a478",
    wall: "#efe9dc",
    trim: "#7a5838",
    ceiling: "#f7f5f0",
    sky: "#b8d6f4",
  },
  lighting: {
    keyColor: "#fff2d6",
    keyIntensity: 2.5,
    rimColor: "#a6ccff",
    rimIntensity: 0.75,
    hemiIntensity: 0.95,
  },
  objects: [
    // Wall architecture & decor
    { id: "blackboard_main", prop: "blackboard_with_tray", mount: { type: "wall", wall: "north", offsetAlongWall: 0, heightY: 5.4 } },
    { id: "clock_main", prop: "wall_clock", mount: { type: "wall", wall: "north", offsetAlongWall: 8.2, heightY: 7.8 } },
    { id: "poster_rules", prop: "poster_frame", mount: { type: "wall", wall: "north", offsetAlongWall: -8.2, heightY: 5.6 } },
    { id: "window_left", prop: "window_frame", mount: { type: "wall", wall: "west", offsetAlongWall: -2.5, heightY: 5.8 } },
    { id: "door_right", prop: "door_frame", mount: { type: "wall", wall: "east", offsetAlongWall: 4.0, heightY: 3.1 } },
    // Ceiling lighting
    { id: "lamp_left", prop: "ceiling_lamp", mount: { type: "ceiling", x: -5.5, z: 0 } },
    { id: "lamp_right", prop: "ceiling_lamp", mount: { type: "ceiling", x: 5.5, z: 0 } },
    // Anchor furniture (floor-grounded)
    { id: "teacher_table", prop: "wooden_table", mount: { type: "floor", x: 0, z: -6.2, rotY: 0 } },
    { id: "bookshelf_corner", prop: "bookshelf_with_books", mount: { type: "floor", x: 9.8, z: -8.6, rotY: 0 } },
    { id: "plant_corner", prop: "potted_plant", mount: { type: "floor", x: -10.5, z: -8.0 } },
    { id: "desk_1", prop: "student_desk", mount: { type: "floor", x: -5.5, z: 0.8 } },
    { id: "chair_1", prop: "chair", mount: { type: "floor", x: -5.5, z: 3.2 } },
    { id: "desk_2", prop: "student_desk", mount: { type: "floor", x: 0.0, z: 0.8 } },
    { id: "chair_2", prop: "chair", mount: { type: "floor", x: 0.0, z: 3.2 } },
    { id: "desk_3", prop: "student_desk", mount: { type: "floor", x: 5.5, z: 0.8 } },
    { id: "chair_3", prop: "chair", mount: { type: "floor", x: 5.5, z: 3.2 } },
    // Story prop mounted flush on teacher's wooden_table
    { id: "hero_jar", prop: "glass_jar_with_lid", mount: { type: "on_surface", target: "teacher_table", offsetX: -1.8, offsetZ: 0.2 } },
  ],
};

export const BEDROOM_PRESET: SetPreset = {
  id: "bedroom",
  kind: "indoor",
  bounds: { width: 18, depth: 16, height: 10, floorY: 0 },
  palette: { floor: "#a8825c", wall: "#e2e6ee", trim: "#f2f0ec", ceiling: "#f8f8f6", sky: "#a8c8f0" },
  objects: [
    { id: "window_bed", prop: "window_frame", mount: { type: "wall", wall: "north", offsetAlongWall: -3.5, heightY: 5.4 } },
    { id: "poster_bed", prop: "poster_frame", mount: { type: "wall", wall: "north", offsetAlongWall: 3.5, heightY: 5.5 } },
    { id: "clock_bed", prop: "wall_clock", mount: { type: "wall", wall: "west", offsetAlongWall: 0, heightY: 7.2 } },
    { id: "door_bed", prop: "door_frame", mount: { type: "wall", wall: "east", offsetAlongWall: 3.5, heightY: 3.1 } },
    { id: "lamp_bed", prop: "ceiling_lamp", mount: { type: "ceiling", x: 0, z: 0 } },
    { id: "desk_bed", prop: "wooden_table", mount: { type: "floor", x: -4.2, z: -5.2 } },
    { id: "chair_bed", prop: "chair", mount: { type: "floor", x: -4.2, z: -2.0 } },
    { id: "bookshelf_bed", prop: "bookshelf_with_books", mount: { type: "floor", x: 5.6, z: -6.8 } },
    { id: "plant_bed", prop: "potted_plant", mount: { type: "floor", x: -7.2, z: 5.2 } },
    { id: "jar_bed", prop: "glass_jar_with_lid", mount: { type: "on_surface", target: "desk_bed", offsetX: 1.5, offsetZ: -0.3 } },
  ],
};

export const SHOP_INTERIOR_PRESET: SetPreset = {
  id: "shop_interior",
  kind: "indoor",
  bounds: { width: 22, depth: 18, height: 10.5, floorY: 0 },
  palette: { floor: "#b8a892", wall: "#f0e2c8", trim: "#6e4628", ceiling: "#f6f2ea", sky: "#c4daf4" },
  objects: [
    { id: "window_shop", prop: "window_frame", mount: { type: "wall", wall: "west", offsetAlongWall: 0, heightY: 5.2 } },
    { id: "clock_shop", prop: "wall_clock", mount: { type: "wall", wall: "north", offsetAlongWall: 0, heightY: 7.6 } },
    { id: "door_shop", prop: "door_frame", mount: { type: "wall", wall: "east", offsetAlongWall: 3.0, heightY: 3.1 } },
    { id: "lamp_shop", prop: "ceiling_lamp", mount: { type: "ceiling", x: 0, z: 0 } },
    { id: "counter_shop", prop: "wooden_table", mount: { type: "floor", x: 0, z: -2.5 } },
    { id: "shelf_shop_l", prop: "bookshelf_with_books", mount: { type: "floor", x: -7.2, z: -7.8 } },
    { id: "shelf_shop_r", prop: "bookshelf_with_books", mount: { type: "floor", x: 7.2, z: -7.8 } },
    { id: "jar_shop", prop: "glass_jar_with_lid", mount: { type: "on_surface", target: "counter_shop", offsetX: -1.4, offsetZ: 0.4 } },
  ],
};

export const SUBURBAN_STREET_PRESET: SetPreset = {
  id: "suburban_street",
  kind: "outdoor",
  bounds: { width: 48, depth: 36, height: 24, floorY: 0 },
  palette: { floor: "#6fa252", road: "#3e4248", sidewalk: "#c8c4bc", sky: "#8ec4f8" },
  objects: [
    { id: "street_plant_l", prop: "potted_plant", mount: { type: "floor", x: -10, z: -8 } },
    { id: "street_plant_r", prop: "potted_plant", mount: { type: "floor", x: 10, z: -8 } },
  ],
};

export const DARK_FOREST_PRESET: SetPreset = {
  id: "dark_forest",
  kind: "outdoor",
  bounds: { width: 48, depth: 40, height: 26, floorY: 0 },
  palette: { floor: "#3a4c34", road: "#4a4036", sidewalk: "#424a38", sky: "#182438" },
  lighting: { keyColor: "#a8c4ff", keyIntensity: 1.4, rimColor: "#ff9e58", rimIntensity: 0.65, hemiSky: "#2c3c5c", hemiGround: "#1c2418", hemiIntensity: 0.6 },
  objects: [
    { id: "forest_jar", prop: "glass_jar_with_lid", mount: { type: "floor", x: 0, z: -3 } },
  ],
};

export const SET_PRESETS: Record<string, SetPreset> = {
  classroom: CLASSROOM_PRESET,
  bedroom: BEDROOM_PRESET,
  shop_interior: SHOP_INTERIOR_PRESET,
  suburban_street: SUBURBAN_STREET_PRESET,
  dark_forest: DARK_FOREST_PRESET,
};
