# The small Thomas (the character on every page but Welcome)

The big figure on Welcome is a small character on every other page. He treats the page's letters as solid:
he stands on the title, runs along it, climbs, falls and can be picked up and thrown. Code: the block
`THE SMALL THOMAS` in `index.html` (`BUD*` / `bud*`), right after the big figure (`FIG_FX`, `figure`), which
is documented in `welcome-stop.md`.

## What he does

- **Leaving Welcome** he shrinks out of the big figure and leaps onto the new title; his flight lasts exactly as long as
  the page's own flow (`morph.T.fly+morph.T.stag`). Between pages he jumps from the old title to the new one.
- **A click on him goes home** (`goHome()`): he leaps to the middle and grows into the big figure. Pointing at him, and
  his very first landing, shows the HOME sign. **A drag picks him up**. A button under him always wins.
- **Mostly nothing.** `budIdle()` alternates 4–9 s of standing with one small thing; every fourth time a bigger one
  (every fifth, and longer pauses, on phones). Twist and disco only while the site's music plays.
- **He keeps still** (`budQuiet()`) while somebody types, a film plays or READ MORE is open. During a film he sits
  down; on the Piano page he sways.
- **Page-specific:** `BUD_HERE` (title pattern → first-visit act, favourite act) with `BUD_STOP` as fallback per page.
  Special moments: `budWon()` (the chess scene on Chess Review ends) and `budCheer()` (contact form sent).
- On Welcome there is only the big figure. He never returns from the sky there.

## How he is built

- **Own characters.** ~150 glyphs plus a background-coloured tile behind each (`acquireGlyph`), never the portrait's pool:
  he costs no page any of its glyph budget. The tiles hide the text behind him through the depth buffer.
- **One unit system on all pages.** X/Y are Welcome layout units: `BUD.U` × tan(angle) seen from the station
  (`budFrame`). He is equally big everywhere; `BUD.c` is 1/22 of his height.
- **Three layers.** (1) `budPose(o)` turns a few numbers into 11 joints (22 floats, order in the comment above
  `budFoot`), with two-bone IK for hands and feet. (2) `BUD_CLIPS` are movements `{s,go(t),end}`; one plays at a time,
  `budPlay()` blends from wherever his joints are, `BUD.q` holds the next steps as functions that are evaluated only
  when their turn comes. (3) `budDraw()` hangs the characters on the bones.
- **Ground.** `budLines(F)` turns the page's items into strips with a height profile (`BUD.lines`, top to bottom;
  `BUD.title` is the first wide one). Stencil lines carry `ln` (`layStencilLine`), typeset lines are grouped by size
  and baseline, covers and buttons are flat. Live scenes (`it.demo`) are not solid. `budTop(ln,x)` is the ground under
  a foot; `budDip()` lets letters give when he lands.
- **The big figure's dances** (`joints:true` in `FIG_FX`: twist, hello, flip, fever) run on a figure made of joints
  only (`budRig`). Effects without `joints` (pop, heart, sand, glitch) cannot be used here. `fx.lead` skips the wait for
  the disco ball, which exists on Welcome only.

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
- Inverted palette: brightness means ink there, so `budDraw` flips his shading (dark suit, light shirt).
- Phones: bigger touch area, 14 px before a press becomes a drag, no side columns to land on, and while he only
  stands or sits he is redrawn ~20 times a second (`calm` clips). A swipe that starts on him lifts him and does not turn the page.

## Checking changes

Feel and frame rate can only be judged in a real browser. For everything else, step the clock instead of
watching: freeze `performance.now`/`requestAnimationFrame`, advance in 17–50 ms steps and look at `BUD.mode`, `BUD.ln`
and the joints `BUD.J` (no NaN, never `on` without ground, never off screen). Test every entry in the list: a new title
is new ground. Try page change, HOME and ROAM while he is held, falling and gone.
