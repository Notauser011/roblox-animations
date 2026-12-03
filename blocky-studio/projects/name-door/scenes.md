# Scene sketch — name-door

The Real-Place Test, run before any shot was written. Every concrete noun the narration says must
exist on screen as a set feature, a scenery prop, a held prop, or an actor. Props marked **NEW** were
built for this video in `src/engine/props/index.ts`.

Cast: `cheese` (the narrator, hero), `dad`, `otto`, `baker`, `mayor`, `teacher`, `keeper`.

---

## Scene 1 — "the town that keeps a list" (set: fireStreet, DAY_SUN + street haze, mid-morning)

1. REAL PLACE: a cobbled market street in a small stone town, mid-morning. Beside the well stands a low
   stone wall, its face cut with one line per family. Some lines are cut deep, some are worn to a smudge.
2. THE SET ALREADY GIVES: cobbles, slate houses with red roofs, raised pavement, fire bowls along the kerb,
   a sky with clouds.
3. WHAT A REAL PHOTO OF THIS MOMENT WOULD SHOW:
   - the well, stone with a little roof and a windlass → PROP `well` at [-4, 2]
   - the list wall beside it, lines cut into the face → PROP `nameWall` [-6, 0.5], w 10, h 5, rows 6, cols 2, **blank 3** (the Quill line, uncut)
   - the baker with a tray of loaves → actor `baker` + held `tray`, at the stall
   - the cake shaped like the crack → a low box with a dark slit on the stall top (vfx `props`), beside the tray
   - a market stall with goods → PROP `marketStall` [3, -1]
   - the mayor at a shop window, practising → actor `mayor` + PROP `shopFront` [7, -7]
   - townsfolk crossing the street → set crowd, `walk` > 0, mood happy
   - a hand cart by the kerb → PROP `cart` [-8, -6]
   - crates and flour sacks against the houses → PROP `crate` ×2, `sack` ×2
   - a lit street lamp on the corner → PROP `streetLamp` [-9, 5]
   - the road out of town → the set's street, running to -Z
4. FOCAL PER SHOT: 1 the wall, 2 the blank line, 3 the cake, 4 the mayor's window, 5 the deep line vs the smudge.
5. ANTI-OCCLUSION: every `insert` on the wall is shot from the wall's side of the actor — the actor stands
   beside the camera-to-wall line, never between them. The blank line is never covered by a body.

## Scene 2 — "our kitchen" (set: kitchen, INTERIOR_NEUTRAL + the bright-fill override, evening)

1. REAL PLACE: a small brick kitchen at night. One window, black outside. A plank table with two chairs,
   a shelf of jars, a coat over the back of a chair.
2. THE SET ALREADY GIVES: brick walls with a tile band, the window, the table, the chairs.
3. WHAT A REAL PHOTO WOULD SHOW:
   - the plank table → set
   - two plastic chairs → set, one pulled out
   - Dad, still in his coat, sitting → actor `dad`
   - a cup in front of him → small cylinder (vfx `props`), on the table
   - a shelf of jars → PROP `shelf` [-13, -9]
   - a pot on the shelf → included in `shelf` jars
   - the black window → set window
   - Cheese standing in the doorway → actor `cheese`
4. FOCAL: Dad's face for the saying; the window behind him for the beat after.
5. ANTI-OCCLUSION: no furniture between the two faces. Shot A over Cheese's shoulder to Dad, shot B a
   close on Dad with the table low in frame, shot C a front two-shot with the table bottom-third.

## Scene 3 — "the schoolyard register" (set: tabletPlaza, DAY_COOL, morning)

1. REAL PLACE: a gravel yard in front of a long dark rock wall. A tall sign board, an unlit fire bowl,
   a bench. A line of kids waiting.
2. THE SET ALREADY GIVES: gravel, the rock wall, the sign board, the fire bowl, the pale town beyond.
3. WHAT A REAL PHOTO WOULD SHOW:
   - the rock wall → set
   - the sign board with the town's rules → PROP `signBoard` [2, -6]
   - the unlit fire bowl → set
   - a bench where two kids sit → PROP `bench` [-6, -3]
   - the line of kids → set crowd, standing, mood neutral
   - the teacher with the register board → actor `teacher` + held `tray` (the board) with a paper slip (vfx)
   - Otto at the back of the line, tall → actor `otto`
   - Cheese at the front → actor `cheese`
4. FOCAL: the register board; then the teacher's face stopping on the name.
5. ANTI-OCCLUSION: the line stands in a shallow arc so no kid hides the teacher's face.

## Scene 4 — "the hundredth year" (set: fireStreet, DUSK_MAGENTA, rain vfx, crowd)

1. REAL PLACE: the same market street at dusk, in rain. The cobbles have split open in a long seam
   down the middle of the market. Water runs into it and does not fill it.
2. THE SET ALREADY GIVES: cobbles, houses, pavement, fire bowls (lit), the kerb.
3. WHAT A REAL PHOTO WOULD SHOW:
   - three market stalls, canvas heavy with rain → PROP `marketStall` ×3
   - the seam in the cobbles, a dark opening → dark box below ground (vfx `props`) + PROP `rubble` ×4 along the lip
   - an overturned cart, one wheel off → PROP `cart` rotated, + PROP `rubble`
   - buckets and crates knocked over → PROP `bucket` ×2, `crate`
   - townsfolk crowded at the edge, soaked → set crowd, mood fear, `walk` 0
   - the fire bowls still burning in the rain → set
   - rain → vfx `rain`, box in front of the camera
   - a lamp with a halo in the wet → PROP `streetLamp`
4. FOCAL: the seam. Every shot of the seam is a low angle from the dry side.
5. ANTI-OCCLUSION: the crowd is placed behind the seam from the camera's side; nobody stands in the seam line.

## Scene 5 — "everyone fails" (set: fireStreet, NIGHT_EMBER, embers, light rain)

1. REAL PLACE: the same market at night. The seam is now a hole with something grey standing half out of it,
   rain running off it. People have brought rope, a cart, a list.
2. THE SET ALREADY GIVES: cobbles, houses (windows lit), fire bowls, the kerb.
3. WHAT A REAL PHOTO WOULD SHOW:
   - the grey shape, half out of the ground, curled → PROP `doorFrame` scaled 3, half-buried, `open` 0
   - the brass handle on it → small glowing box (vfx `props`), warm gold
   - Otto with a rope → actor `otto` + PROP `rope` (coil) then `rope` (taut)
   - the baker's cart shoved over the hole → PROP `cart`
   - splinters where the cart came back → PROP `rubble` (small, pale)
   - the mayor with the list in his hands → actor `mayor`, paper (vfx `props`)
   - the crowd pressing back → set crowd, mood fear
   - embers off the fire bowls → vfx `embers`
   - the lamp, still lit → PROP `streetLamp`
4. FOCAL: the handle — one `insert` that shows it is a handle, not a claw.
5. ANTI-OCCLUSION: the handle shot is from below the shape's curl, with nobody between.

## Scene 6 — "the bowl" (set: fireStreet, NIGHT_EMBER, crowd in a ring)

1. REAL PLACE: the market at night, the crowd in a ring around a stool with a bowl of paper slips on it.
2. THE SET ALREADY GIVES: cobbles, houses, fire bowls.
3. WHAT A REAL PHOTO WOULD SHOW:
   - a stool with a bowl → PROP `stool` + PROP `bucket`
   - paper slips in the bowl → small pale boxes (vfx `props`)
   - the mayor holding the bowl out → actor `mayor`
   - the crowd in a ring, faces lit from below → set crowd, mood fear
   - the open door behind them, warm light coming up out of it → PROP `doorFrame` scaled 3 + vfx `flame` glow low
   - fire bowls → set
   - the lamp → PROP `streetLamp`
4. FOCAL: the slip with the name; then Cheese's face.
5. ANTI-OCCLUSION: the bowl is held at chest height, camera at chest height, the crowd behind.

## Scene 7 — "down the stairs" (set: fireStreet edge, NIGHT_EMBER → below)

1. REAL PLACE: the lip of the hole. Stone steps go down into a lit space. The steps are swept.
2. THE SET ALREADY GIVES: the street, the kerb, the houses behind.
3. WHAT A REAL PHOTO WOULD SHOW:
   - the top of the steps, swept clean → PROP **NEW** `stairs`, steps 7, width 5
   - two lamps standing at the bottom, lit → PROP `streetLamp` ×2 with `glow` 1
   - rubble at the lip → PROP `rubble`
   - the door frame standing open above → PROP `doorFrame` scaled 3, `open` 1
   - Cheese at the top step → actor `cheese`
   - Otto at the lip, not following → actor `otto`
4. FOCAL: the steps going down (a vertical line in a 9:16 frame).
5. ANTI-OCCLUSION: the camera is at the lip, above and behind Cheese, so the stairs are never blocked.

## Scene 8 — "the street below" (set: waterStreet, PEACH_HIGHKEY + lamps, no rain)

1. REAL PLACE: the same street, but newer. Pale plaster, blue-grey roofs, swept cobbles, no fire bowls.
   Lamps every few paces. The air is warm and still.
2. THE SET ALREADY GIVES: the street, the houses, the pavement.
3. WHAT A REAL PHOTO WOULD SHOW:
   - the same street in pale plaster → set `waterStreet`
   - lamps down both sides, all lit → PROP `streetLamp` ×3
   - the name wall at the end, taller than a house → PROP `nameWall` [0, -14], w 22, h 11, rows 9, cols 3, **mark 14** (Quill, cut deep and pale)
   - a bench under the wall → PROP `bench`
   - the well, dry → PROP `well` far left
   - the keeper on the bench → actor `keeper`
   - Cheese arriving → actor `cheese`
4. FOCAL: the marked line on the wall (one `insert`), then the keeper's face.
5. ANTI-OCCLUSION: Cheese stands to the side of the wall, never in front of the marked line.

## Scene 9 — "coda" (set: waterStreet → fireStreet, PEACH_HIGHKEY → DUSK_MAGENTA)

1. REAL PLACE: below, the wall with the keeper and Cheese; above, the same market wall at dusk, the blank
   line still blank, kids walking past it.
2. THE SET ALREADY GIVES: both streets.
3. WHAT A REAL PHOTO WOULD SHOW:
   - the big wall, the bench, the keeper, Cheese → as Scene 8
   - the small town wall, blank line, well → as Scene 1
   - two kids walking past, not stopping → set crowd, `walk` 1, mood happy
   - the lamp at dusk → PROP `streetLamp`
4. FOCAL: the blank line above; the marked line below. The last image is the two lines, one above, one below.
5. ANTI-OCCLUSION: the walking kids pass behind the wall, never in front of the blank line.

---

## Noun sweep — every concrete noun in the script

| Noun in the narration | Where it lives on screen |
|---|---|
| ground, town, street, market, cobbles, road | set (fireStreet / waterStreet) |
| name, list, line, stone, wall, wall of names | `nameWall` (small above, big below) |
| well | `well` (Scene 1, Scene 8) |
| baker | actor `baker` + `tray` |
| cake shaped like the crack | box + dark slit on the stall (vfx `props`) |
| crack | dark opening + `rubble` (Scene 4) |
| mayor | actor `mayor` |
| window | `shopFront` (Scene 1) |
| smudge / blank line | `nameWall` `blank: 3` |
| Otto | actor `otto` |
| teacher, register | actor `teacher` + `tray` board (Scene 3) |
| Dad | actor `dad` (Scene 2) |
| grey shape, fist, handle, brass, door, house | `doorFrame` scaled 3 + glowing handle (Scene 5) |
| rope | **NEW** `rope` (coil and taut) |
| cart | `cart` |
| splinters | `rubble` |
| bowl | `bucket` on `stool` |
| stairs | **NEW** `stairs` |
| lamps | `streetLamp` |
| Quill (carved) | `nameWall` `mark: 14` |
| old woman | actor `keeper` |

No noun is left unplaced. Two props were added for this story (`rope`, `stairs`) and one (`nameWall`) is
used at two scales so the town's list and the real wall rhyme.
