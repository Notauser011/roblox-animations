# Reusable 3D Prop Library (`blocky-studio/src/engine/props/index.ts`)

Every prop placed by `placeProps()` is automatically grounded to `y = 0` (or explicit `y`) using `THREE.Box3` (`groundToY`), so **zero objects ever float or sink**.

## Growth Rule
Whenever a new Short needs a prop that is not listed below:
1. Build and register it in `blocky-studio/src/engine/props/index.ts` (use `std`, `box`, `cyl`, `sh`).
2. Append one row to this file.
3. Reuse it in future Shorts.

## Buildings & Structures
| ID | Key params | Notes |
|---|---|---|
| `house` | `width`, `depth`, `height`, `roofHeight`, `color`, `roofColor`, `doorColor` | Pitched-roof house |
| `shopFront` | `width`, `depth`, `height`, `color`, `trimColor`, `stripes` | Striped awning + window |
| `oven` | `width`, `depth`, `height`, `open` (0..1) | Brick oven with hinged door |
| `doorFrame` | `width`, `height`, `open` (0..1) | Hinged door frame |
| `well` | `radius`, `color`, `roofColor` | Stone town well |
| `streetLamp` | `height`, `glowColor`, `glow` | Emissive lantern post |
| `fence` | `length`, `color` | Wooden picket rail |
| `nameWall` | `width`, `height`, `rows`, `cols`, `blank`, `mark` | Monument wall |
| `stairs` | `steps`, `width`, `rise`, `run` | Stone steps |

## Furniture & Interiors
| ID | Key params | Notes |
|---|---|---|
| `table` | `length`, `width`, `height`, `color` | Wooden table |
| `chair` | `height`, `color` | Wooden chair |
| `bench` | `length`, `color` | Park/street bench |
| `counter` | `length`, `depth`, `height`, `topColor` | Kitchen/shop counter |
| `shelf` | `width`, `height`, `boards`, `jars` | Open shelf with jars |
| `stool` | `color` | 3-leg stool |
| `bookshelf` | `width`, `height`, `color` | Full bookcase |
| `bed` | `width`, `length`, `color`, `frameColor` | Bed with pillow & headboard |
| `desk` | `length`, `width`, `height`, `color` | Desk with glowing laptop |
| `tvStand` | `color`, `screenColor` | Media console + TV |

## Street & Set Dressing
| ID | Key params | Notes |
|---|---|---|
| `marketStall` | `width`, `depth`, `color`, `goods` | Stall with canopy & goods |
| `signBoard` | `width`, `height`, `color`, `tilt` | Standing sign |
| `mailbox` | `color`, `postColor` | Street mailbox with flag |
| `trashCan` | `color` | Metal street bin |
| `fireHydrant` | `color` | Street hydrant |
| `flowerPot` | `color`, `potColor`, `leafColor` | Potted flowers |
| `trafficCone` | `color` | Striped safety cone |
| `fountain` | `radius`, `color` | Tiered stone plaza fountain |
| `statue` | `color` | Pedestal statue |
| `crate` | `size`, `color` | Wooden crate |
| `barrel` | `height`, `radius`, `color` | Iron-banded barrel |
| `sack` | `color` | Tied cloth sack |
| `bucket` | `color` | Metal bucket |
| `cart` | `color` | Two-wheel handcart |
| `rubble` | `count`, `color` | Scattered bricks |
| `rope` | `taut`, `length`, `rise`, `radius` | Coiled or taut rope |

## Nature
| ID | Key params | Notes |
|---|---|---|
| `tree` | `trunkHeight`, `trunkColor`, `leafColor` | Blocky low-poly tree |
| `bush` | `color` | Low-poly bush |
| `puddle` | `radius`, `color` | Glossy wet puddle |

## Held Props (`actor.prop`)
`spear`, `crowbar`, `broom`, `bucket`, `tray`, `spatula`, `torch`, `bread`
