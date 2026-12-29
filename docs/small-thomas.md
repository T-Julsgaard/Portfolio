# The small Thomas (the character on every page but Welcome)

The big figure on Welcome is a small character on every other page. He treats the page's letters as solid:
he stands on the title, runs along it, climbs, falls and can be picked up and thrown. Code: the block
`THE SMALL THOMAS` in `index.html` (`BUD*` / `bud*`), right after the big figure (`FIG_FX`, `figure`), which
is documented in `welcome-stop.md`.

## What he does

- **He is the big figure, not a copy** (the user's most important wish). On Welcome's last frame `budTake()` lifts the
  big figure's characters out of the page and the small one takes over in exactly their places. He crouches at full size,
  leaps and shrinks in the air. Coming home is the same in reverse; he lands in the big figure's place and settles into
  the picture (clips `jump` with `grow`, then `rest`). His flight lasts exactly as long as the page's own flow
  (`morph.T.fly+morph.T.stag`). Between pages he jumps from the old title to the new one, in varying ways.
- **A click on him goes home** (`goHome()`). Pointing at him, and his very first landing, shows HOME (`budSign`): H on one
  side of his head, ME on the other, his head is the O. His body dims, his face brightens, he looks straight ahead. He
  does **not** raise an arm (the user asked for that to go). **A drag picks him up**. A button under him always wins.
- **What he does by himself.** `budIdle()`: 1.8–5.2 s of standing (5–12 s on phones), then the next card of a shuffled deck
  that alternates something with movement (`run`, `leap`, `bounce`, `letters`, `explore`, `slip`…) and something quiet
  (`look`, `knock`, `rest`…). `BUD_ACTS` turns a name into steps. Twist and disco only while the site's music plays.
- **He is not always good at it.** `leap` crosses the gap between two words; a third of the time he is too short, catches the
  edge and pulls himself up. `budClimb` sometimes needs two jumps. Some arrivals on a new title are too short as well.
- **Sitting** lasts 12–42 s, random (`rest`, `watch`).
- **He keeps still** (`budQuiet()`) while somebody types, a film plays or READ MORE is open. He sits through the whole
  film (`sit(…,budFilm)`); on the Piano page he sways.
- **Page-specific:** `BUD_HERE` (title pattern → first-visit act, favourite act) with `BUD_STOP` as fallback per page.
  Special moments: `budWon()` (the chess scene on Chess Review ends) and `budCheer()` (contact form sent).
- On Welcome there is only the big figure. He never returns from the sky there.

## How he is built

- **The same characters.** `BUD_R` is the big figure's own picture (`WFIG.scene`, 1,120 characters) plus 355 tiles behind
  it, one per 2×2 cells. All come from `acquireGlyph`, never the portrait's pool: he costs no page any of its glyph
  budget. The tiles hide the text behind him through the depth buffer.
- **Readable when small.** At 4.2 units (the big one: 9.36) his dots are smaller than a pixel and would vanish. `BUD_LOOK`
  makes the characters larger and brighter and lets the tiles carry the picture's tone, growing with `far` (0 at full size,
  1 small), so nothing jumps while he shrinks. Phones have no edge smoothing and dark ink on a light page reads weaker:
  both have their own values (`BUD_LOOK_INV` for the light palette). Compare side by side on the real page when tuning.
- **Skin on bones.** `BUD_CELLS` stores each character as an offset from its bone; `budSkin()` puts them back for any
  pose. In the rest pose the result is the picture itself, to a third of a pixel. That is what makes the change
  between big and small invisible, so check it after touching joints or proportions (`BUD_J`, `BUD_L`).
- **One unit system on all pages.** X/Y are Welcome layout units: `BUD.U` × tan(angle) seen from the station
  (`budFrame`). He is equally big everywhere; `BUD.c` is 1/22 of his height.
- **Three layers.** (1) `budPose(o)` turns a few numbers into 11 joints (22 floats, order in the comment above
  `budFoot`), with two-bone IK for hands and feet. (2) `BUD_CLIPS` are movements `{s,go(t),end}`; one plays at a time,
  `budPlay()` blends from wherever his joints are, `BUD.q` holds the next steps as functions that are evaluated only
  when their turn comes. (3) `budSkin()` and `budDraw()` hang the characters on the bones. `budLimbs()` keeps every limb
  its own length while one clip blends into the next.
- **Ground.** `budLines(F)` turns the page's items into strips with a height profile (`BUD.lines`, top to bottom;
  `BUD.title` is the first wide one). Stencil lines carry `ln` (`layStencilLine`), typeset lines are grouped by size
  and baseline, covers and buttons are flat. Live scenes (`it.demo`) are not solid. `budTop(ln,x)` is the ground under
  a foot; `budDip()` lets letters give when he lands.
- **The big figure's dances** (`joints:true` in `FIG_FX`: twist, hello, flip, fever) run on his characters directly, cell
  by cell; a second figure made of joints only (`budRig`) tells the clips where his joints are meanwhile. Effects without
  `joints` (pop) cannot be used here. `fx.lead` skips the wait for the disco ball, which exists on Welcome only.

## Between big and small

- `snapshotPage(k)` gets the coming page and calls `budTake(k)`. The big figure's characters are left out of the page flow:
  they stay together as him instead of turning into text. Differences in place fade within 0.26 s (`B.co`).
- On the way home `flowIn` sets `figure.wait` when `budComing(F)`: the big figure's items (`it.me`) stand in place, invisible,
  until he lands. `updateFigure` then shows them (`figRest()`) and `budDrop()` removes the small one. While `figure.wait`
  is on, a click on the figure does nothing. There must never be two of him, and never none.
- `B.lit`: while he changes size he is brighter and nearer than the flying letters, otherwise he drowns in them.
- If he is `gone`, or the 'classic' figure is chosen, there is nothing to hand over and the page simply builds the big one.

## Picked up and thrown

`budGrab` → mode `held`, `budThrow` → mode `rag`, `budRagEnd` → back to clips. Verlet, fixed 120 steps a second
(`budRagStep`): sticks between the joints, minimum distances against folding, weak kicking while held.

- Lines are **one-way**: solid only from above (compared with the position at the start of the step), so he can be
  dragged up through text. The ragdoll uses the flat `ln.top`, not the profile: letters of different height would let
  limbs fall through. The side columns are added by `budSolids()` (desktop only), as they stand at that moment.
- Let go slowly just above a line: he lands on his feet. Otherwise he tumbles, lies for a moment, sits up, shakes his
  head and climbs back (`budClimb`), or pulls himself up if he ended below the edge.
- Off the screen: mode `gone`, 4–5 s, then `budSky()` drops him onto the title of whatever page is open by then.

## Modes

`off` (Welcome, Roam: no characters allocated) · `on` · `held` · `rag` · `gone` · `home` (growing back) · `leave`
(Roam: his characters fly into the portrait). Every page change goes through `budPage(F)` whatever the mode.

## Invariants and traps

- `BUD.ln===null` or `BUD.air` means no ground under him. Clips that assume ground must not start then: the hover and
  quiet shortcuts in `budNext()` check both, otherwise he teleports up from a line he is hanging from.
- He has his own clock and `dt` (cap 0.12 s): `frame()` caps lower, and he would land after the text.
- Changes that move the text without turning the page (READ MORE) need `budRelay(F)`.
- Reduced motion: he stands still near the end of the title, a click goes home, he cannot be dragged.
- Light palette: he is drawn in ink like the big figure (`setImgColor`), without a flip of his shading.
- The tiles behind H and ME must stop at the gap around his head, otherwise they cover half his face.
- He cannot reach the ground with his hands (short arms, as in the picture): no push-ups, no knocking by hand.
- Phones: bigger touch area, 14 px before a press becomes a drag, no side columns to land on, and while he only
  stands or sits he is redrawn ~20 times a second (`calm` clips). A swipe that starts on him lifts him and does not turn the page.

## Checking changes

Feel and frame rate can only be judged in a real browser. For everything else, step the clock instead of
watching: freeze `performance.now`/`requestAnimationFrame`, advance in 17–50 ms steps and look at `BUD.mode`, `BUD.ln`
and the joints `BUD.J` (no NaN, never `on` without ground, never off screen). Test every entry in the list: a new title
is new ground. Try page change, HOME and ROAM while he is held, falling and gone, HOME cut short by another page, and
leaving Welcome in the middle of a dance. Look at the change of size as a strip of frames in both palettes.
