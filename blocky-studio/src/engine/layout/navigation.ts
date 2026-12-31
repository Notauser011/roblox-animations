// Character-vs-furniture collision prevention & 2D grid A* pathfinding.
export type Footprint2D = {
  id: string;
  minX: number;
  maxX: number;
  minZ: number;
  maxZ: number;
};

export type StandSide = "front" | "back" | "left" | "right";

export type StandNearSpec = {
  near: string;
  side: StandSide;
  clearance?: number;
};

export const CHARACTER_RADIUS = 0.45;

/** Compute a padded 2D XZ footprint for a floor furniture item. */
export const makeFootprint = (
  id: string,
  x: number,
  z: number,
  sizeX: number,
  sizeZ: number,
  rotYDeg = 0,
  pad = CHARACTER_RADIUS,
): Footprint2D => {
  const rad = (rotYDeg * Math.PI) / 180;
  const hx = (Math.abs(Math.cos(rad)) * sizeX + Math.abs(Math.sin(rad)) * sizeZ) / 2;
  const hz = (Math.abs(Math.sin(rad)) * sizeX + Math.abs(Math.cos(rad)) * sizeZ) / 2;
  return {
    id,
    minX: x - hx - pad,
    maxX: x + hx + pad,
    minZ: z - hz - pad,
    maxZ: z + hz + pad,
  };
};

/** Place a character declaratively outside a furniture footprint, facing it. */
export const standNear = (
  fp: Footprint2D,
  side: StandSide,
  clearance = 0.55,
  rawPad = CHARACTER_RADIUS,
): { pos: [number, number]; yaw: number } => {
  const cx = (fp.minX + fp.maxX) / 2;
  const cz = (fp.minZ + fp.maxZ) / 2;
  const minX = fp.minX + rawPad;
  const maxX = fp.maxX - rawPad;
  const minZ = fp.minZ + rawPad;
  const maxZ = fp.maxZ - rawPad;
  switch (side) {
    case "front":
      return { pos: [cx, maxZ + clearance], yaw: 180 }; // facing -Z toward furniture
    case "back":
      return { pos: [cx, minZ - clearance], yaw: 0 }; // facing +Z toward furniture
    case "left":
      return { pos: [minX - clearance, cz], yaw: 90 }; // facing +X toward furniture
    case "right":
      return { pos: [maxX + clearance, cz], yaw: -90 }; // facing -X toward furniture
  }
};

export const isInsideObstacle = (x: number, z: number, obstacles: Footprint2D[], ignoreIds?: Set<string>) =>
  obstacles.some((o) => (!ignoreIds || !ignoreIds.has(o.id)) && x > o.minX && x < o.maxX && z > o.minZ && z < o.maxZ);

/** 2D grid A* pathfinding around padded solid furniture footprints. */
export const findPath2D = (
  start: [number, number],
  goal: [number, number],
  obstacles: Footprint2D[],
  step = 0.5,
  bounds: { minX: number; maxX: number; minZ: number; maxZ: number } = { minX: -14, maxX: 14, minZ: -12, maxZ: 12 },
): [number, number][] => {
  const blocked = (x: number, z: number) =>
    x < bounds.minX || x > bounds.maxX || z < bounds.minZ || z > bounds.maxZ || isInsideObstacle(x, z, obstacles);

  const key = (ix: number, iz: number) => `${ix},${iz}`;
  const toGrid = (x: number, z: number): [number, number] => [Math.round(x / step), Math.round(z / step)];
  const toWorld = (ix: number, iz: number): [number, number] => [ix * step, iz * step];

  const [sx, sz] = toGrid(start[0], start[1]);
  const [gx, gz] = toGrid(goal[0], goal[1]);

  if (sx === gx && sz === gz) return [start, goal];

  type Node = { ix: number; iz: number; g: number; f: number };
  const open: Node[] = [{ ix: sx, iz: sz, g: 0, f: Math.hypot(gx - sx, gz - sz) }];
  const cameFrom = new Map<string, [number, number]>();
  const gScore = new Map<string, number>([[key(sx, sz), 0]]);
  const closed = new Set<string>();

  const dirs: [number, number, number][] = [
    [1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1],
    [1, 1, 1.414], [1, -1, 1.414], [-1, 1, 1.414], [-1, -1, 1.414],
  ];

  let iter = 0;
  while (open.length && iter++ < 4000) {
    let bestIdx = 0;
    for (let i = 1; i < open.length; i++) if (open[i].f < open[bestIdx].f) bestIdx = i;
    const cur = open.splice(bestIdx, 1)[0];
    const ck = key(cur.ix, cur.iz);
    if (cur.ix === gx && cur.iz === gz) {
      const path: [number, number][] = [];
      let p: [number, number] | undefined = [cur.ix, cur.iz];
      while (p) {
        path.push(toWorld(p[0], p[1]));
        p = cameFrom.get(key(p[0], p[1]));
      }
      path.reverse();
      path[0] = start;
      path[path.length - 1] = goal;
      return path;
    }
    closed.add(ck);
    for (const [dx, dz, cost] of dirs) {
      const nx = cur.ix + dx;
      const nz = cur.iz + dz;
      const nk = key(nx, nz);
      if (closed.has(nk)) continue;
      const [wx, wz] = toWorld(nx, nz);
      if (!(nx === gx && nz === gz) && !(nx === sx && nz === sz) && blocked(wx, wz)) continue;
      const tentative = cur.g + cost;
      if (tentative < (gScore.get(nk) ?? Infinity)) {
        cameFrom.set(nk, [cur.ix, cur.iz]);
        gScore.set(nk, tentative);
        const h = Math.hypot(gx - nx, gz - nz);
        open.push({ ix: nx, iz: nz, g: tentative, f: tentative + h });
      }
    }
  }
  return [start, goal];
};
