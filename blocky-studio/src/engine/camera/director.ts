// CAMERA DIRECTOR — turn a shot's intent ("medium shot of the baker, looking at the puddle")
// into proper camera keys, so framing no longer depends on hand-placed numbers.
//
// Rules baked in (they fix the classic v1 failures):
//  1. eye-line framing: a character is framed at TORSO (medium/wide) or HEAD height (close-up), never at the legs
//  2. the camera never sits between the viewer and the focal object: if the straight line from the focal
//     point to the camera passes near the subject, the camera rotates aside until it does not
//  3. push-in on nearly every shot (the measured style), by growing the radius ~14% over the shot
//  4. a close-up of a character is at least 4 studs away (no face clipping); inserts target the object
//
// Author shots with:  framing: { shot: "medium", focal: [-3, 1.5, -6], yaw: 40 }
// and leave "camera" out. Raw camera keys still work for special moves (whip pans, crashes).
import * as THREE from "three";
import type { CameraSpec } from "./eval";
import type { ShotSpec } from "../../schema/shots";

export type FramingSpec = {
  shot: "wide" | "medium" | "close" | "insert" | "overShoulder";
  /** the look-at point when the shot is about an OBJECT: [x, y, z] (y defaults to 1.5 = knee height) */
  focal?: [number, number] | [number, number, number];
  /** camera heading around the subject in degrees (0 = straight in front, + = clockwise seen from above). default 35 */
  yaw?: number;
  /** "in" (default) = slow push-in; "out" = slow pull-back; "still" = no move */
  dolly?: "in" | "out" | "still";
  /** distance multiplier for special cases (default 1) */
  dist?: number;
};

/** subject ground position, following a path's start when the actor travels */
const subjectOf = (spec: ShotSpec): [number, number] => {
  const a = spec.actors[0];
  if (!a) return [0, 0];
  if (a.path?.length) return a.path[0].pos;
  return a.pos;
};

/** keep the camera out of the sight line focal->subject: rotate it aside until clear */
const clearOfSubject = (focal: THREE.Vector3, subject: THREE.Vector3, base: number, minSep = 22) => {
  const toSubject = Math.atan2(subject.x - focal.x, subject.z - focal.z) * (180 / Math.PI);
  // angles are measured around +Z; if the camera heading is within minSep of the subject heading, move it away
  let yaw = base;
  let d = yaw - toSubject;
  d = Math.atan2(Math.sin(d * (Math.PI / 180)), Math.cos(d * (Math.PI / 180))) * (180 / Math.PI);
  if (Math.abs(d) < minSep) yaw = toSubject + (d >= 0 ? minSep : -minSep);
  return yaw;
};

export const framingCamera = (f: FramingSpec, spec: ShotSpec): CameraSpec => {
  const frames = spec.frames;
  const [sx, sz] = subjectOf(spec);
  const subj = new THREE.Vector3(sx, 2.8, sz);   // torso centre of the first actor
  const yaw0 = f.yaw ?? 35;
  const distMul = f.dist ?? 1;
  let target: THREE.Vector3, dist: number, camY: number;

  switch (f.shot) {
    case "wide":          dist = 18; camY = 5.2;  target = subj.clone().setY(2.6); break;
    case "medium":        dist = 9.5; camY = 4.6; target = subj.clone().setY(3.0); break;
    case "close":         dist = 4.6; camY = 4.7; target = subj.clone().setY(4.5); break;
    case "overShoulder":  dist = 4.2; camY = 4.8; target = subj.clone().setY(4.3); break;
    case "insert": {
      if (!f.focal) throw new Error(`shot ${spec.id}: framing "insert" needs "focal"`);
      const [fx, fy, fz] = f.focal.length === 3 ? f.focal : [f.focal[0], 1.5, f.focal[1]];
      target = new THREE.Vector3(fx, fy, fz);
      dist = 3.6; camY = Math.max(2.2, fy + 1.1);
      break;
    }
    default:          dist = 9.5; camY = 4.6; target = subj.clone(); break;
  }

  if (f.focal && f.shot !== "insert") {
    // the shot shows the character REACTING TO the object: frame both — aim between subject and object,
    // and keep the camera from standing in the object's light (rule 2)
    const [fx, fy, fz] = f.focal.length === 3 ? f.focal : [f.focal[0], 1.5, f.focal[1]];
    const focal = new THREE.Vector3(fx, fy, fz);
    target = subj.clone().lerp(focal, 0.62).setY(Math.max(1.4, (fy + subj.y) / 2));
    dist = Math.max(dist, subj.distanceTo(focal) * 1.25) * distMul;
    const yaw = clearOfSubject(focal, subj, yaw0);
    const cam = new THREE.Vector3(
      target.x + dist * Math.sin(yaw * (Math.PI / 180)),
      // only a gentle lift: at wide distances the old 0.16 * dist turned every
      // two-shot into a crane shot looking down on the crowd's heads
      camY + Math.min(1.2, dist * 0.06),
      target.z + dist * Math.cos(yaw * (Math.PI / 180)),
    );
    const end = f.dolly === "still" ? cam.clone() : cam.clone().multiplyScalar(f.dolly === "out" ? 1.14 : 0.86).setY(cam.y);
    return { keys: [{ f: 0, pos: cam.toArray(), target: target.toArray(), ease: "linear" }, { f: frames, pos: end.toArray(), target: target.toArray() }] };
  }

  const yaw = f.shot === "insert" && f.focal ? clearOfSubject(new THREE.Vector3(...(f.focal.length === 3 ? f.focal : [f.focal[0], 1.5, f.focal[1]])), subj, yaw0) : yaw0;
  const cam = new THREE.Vector3(target.x + dist * distMul * Math.sin(yaw * (Math.PI / 180)), camY, target.z + dist * distMul * Math.cos(yaw * (Math.PI / 180)));
  const k = f.dolly === "still" ? 1 : f.dolly === "out" ? 1.14 : 0.86;
  const end = cam.clone().sub(target).multiplyScalar(k).add(target);
  return {
    keys: [
      { f: 0, pos: cam.toArray(), target: target.toArray(), ease: "linear" },
      { f: frames, pos: end.toArray(), target: target.toArray() },
    ],
  };
};
