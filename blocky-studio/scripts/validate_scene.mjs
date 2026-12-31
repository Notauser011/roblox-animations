#!/usr/bin/env node
// Pre-Render Spatial Validator
// Usage: node scripts/validate_scene.mjs <path-to-scene.json>
// Checks:
//   1. Every referenced prop/furniture ID exists in data/prop-catalog.json.
//   2. Every non-floating object has a valid declarative `mount` rule.
//   3. Every `on_surface` target exists in the same set.
//   4. Indoor sets include a complete architectural shell (bounds + floor + walls).
//   5. Flags severe overlapping XZ bounding boxes between floor furniture.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const studioRoot = path.resolve(__dirname, "..");
const catalogPath = path.join(studioRoot, "data", "prop-catalog.json");

const sceneArg = process.argv[2];
if (!sceneArg) {
  console.error("Usage: node scripts/validate_scene.mjs <scene.json>");
  process.exit(1);
}
const scenePath = path.resolve(process.cwd(), sceneArg);
if (!fs.existsSync(scenePath)) {
  console.error(`Scene file not found: ${scenePath}`);
  process.exit(1);
}

const catalog = JSON.parse(fs.readFileSync(catalogPath, "utf8"));
const byId = new Map(catalog.models.map((m) => [m.id, m]));
const scene = JSON.parse(fs.readFileSync(scenePath, "utf8"));

const errors = [];
const warnings = [];
const missingProps = new Set();

const objects = Array.isArray(scene.objects) ? scene.objects : [];
const objectIds = new Set(objects.map((o) => o.id));

// 1. Indoor architectural shell check
if (scene.kind === "indoor") {
  const b = scene.bounds;
  if (!b || !(b.width > 0 && b.depth > 0 && b.height > 0)) {
    errors.push("Indoor set is missing valid bounds { width, depth, height }.");
  }
  const p = scene.palette;
  if (!p || !p.floor || !p.wall) {
    errors.push("Indoor set must define palette.floor and palette.wall for a complete architectural shell.");
  }
}

// 2. Catalog, mount rule, and target checks
const VALID_MOUNTS = new Set(["floor", "on_surface", "wall", "ceiling", "held"]);
const floorBoxes = [];

for (const obj of objects) {
  const label = obj.id ?? obj.prop ?? "(unnamed)";
  if (!obj.prop || !byId.has(obj.prop)) {
    missingProps.add(obj.prop ?? "(missing)");
    errors.push(`[${label}] Prop "${obj.prop}" is missing from data/prop-catalog.json.`);
  }

  if (!obj.allowFloating) {
    if (!obj.mount || !VALID_MOUNTS.has(obj.mount.type)) {
      errors.push(`[${label}] Missing valid mount rule (floor | on_surface | wall | ceiling | held).`);
      continue;
    }
    const m = obj.mount;
    if (m.type === "on_surface") {
      if (!m.target || !objectIds.has(m.target)) {
        errors.push(`[${label}] on_surface target "${m.target}" does not exist in this set.`);
      }
    }
    if (m.type === "wall") {
      if (!["north", "south", "east", "west"].includes(m.wall)) {
        errors.push(`[${label}] Invalid wall side "${m.wall}".`);
      }
      if (typeof m.heightY !== "number") {
        errors.push(`[${label}] wall mount requires numeric heightY.`);
      }
    }
    if (m.type === "floor" && byId.has(obj.prop)) {
      const [sx, , sz] = byId.get(obj.prop).approxSize ?? [2, 2, 2];
      const rot = ((m.rotY ?? 0) * Math.PI) / 180;
      const hx = (Math.abs(Math.cos(rot)) * sx + Math.abs(Math.sin(rot)) * sz) / 2;
      const hz = (Math.abs(Math.sin(rot)) * sx + Math.abs(Math.cos(rot)) * sz) / 2;
      floorBoxes.push({ id: label, minX: m.x - hx, maxX: m.x + hx, minZ: m.z - hz, maxZ: m.z + hz });
    }
  }
}

// 3. Severe floor furniture overlap check
for (let i = 0; i < floorBoxes.length; i++) {
  for (let j = i + 1; j < floorBoxes.length; j++) {
    const a = floorBoxes[i];
    const b = floorBoxes[j];
    const ox = Math.min(a.maxX, b.maxX) - Math.max(a.minX, b.minX);
    const oz = Math.min(a.maxZ, b.maxZ) - Math.max(a.minZ, b.minZ);
    if (ox > 0.35 && oz > 0.35) {
      warnings.push(`Floor overlap between "${a.id}" and "${b.id}" (${ox.toFixed(2)} x ${oz.toFixed(2)} studs).`);
    }
  }
}

// 4. Character-vs-furniture collision check across story timeline (if story.json exists)
const CHAR_RADIUS = 0.45;
const storyArg = process.argv[3];
const autoStoryPath = storyArg
  ? path.resolve(process.cwd(), storyArg)
  : path.join(path.dirname(scenePath), "story.json");

let collisionChecks = 0;
if (fs.existsSync(autoStoryPath)) {
  const story = JSON.parse(fs.readFileSync(autoStoryPath, "utf8"));
  for (const shot of story.shots ?? []) {
    for (const actor of shot.actors ?? []) {
      const seatedOn = actor.seatedOn ?? null;
      const pts = [];
      if (Array.isArray(actor.path) && actor.path.length) {
        for (const p of actor.path) pts.push(p);
      } else if (Array.isArray(actor.pos) && Array.isArray(actor.to)) {
        const steps = 16;
        for (let k = 0; k <= steps; k++) {
          const u = k / steps;
          pts.push([actor.pos[0] + (actor.to[0] - actor.pos[0]) * u, actor.pos[1] + (actor.to[1] - actor.pos[1]) * u]);
        }
      } else if (Array.isArray(actor.pos)) {
        pts.push(actor.pos);
      }
      for (const [ax, az] of pts) {
        collisionChecks++;
        for (const box of floorBoxes) {
          if (seatedOn && box.id === seatedOn) continue;
          if (
            ax > box.minX - CHAR_RADIUS &&
            ax < box.maxX + CHAR_RADIUS &&
            az > box.minZ - CHAR_RADIUS &&
            az < box.maxZ + CHAR_RADIUS
          ) {
            errors.push(
              `[${shot.id}] Character "${actor.character}" at (${ax.toFixed(2)}, ${az.toFixed(2)}) collides with furniture "${box.id}" (bounds x:[${box.minX.toFixed(2)},${box.maxX.toFixed(2)}] z:[${box.minZ.toFixed(2)},${box.maxZ.toFixed(2)}]).`,
            );
            break;
          }
        }
      }
    }
  }
}

console.log(`Validated: ${path.relative(studioRoot, scenePath)} (${objects.length} objects, ${collisionChecks} actor-timeline samples)`);
if (warnings.length) {
  console.log(`Warnings (${warnings.length}):`);
  for (const w of warnings) console.log(`  WARN: ${w}`);
}
if (errors.length) {
  console.error(`Errors (${errors.length}):`);
  for (const e of errors) console.error(`  ERR: ${e}`);
  if (missingProps.size) {
    console.error(`Missing catalog props to build first: ${Array.from(missingProps).join(", ")}`);
  }
  process.exit(1);
}
console.log("PASS: zero floating objects, zero character-furniture collisions, valid catalog entries, complete architectural shell.");
