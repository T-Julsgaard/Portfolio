# Welcome stop (live GitHub data, mini-me, section nav, commit banner)

The figure's `kind:'me'` click area also defines where wheel and pinch zoom finish. Keep it centred
on the resting figure. The camera uses those fixed bounds through every dance (see `journey.md`).

## 2026-12-30: contribution tooltips wait for the calendar

Desktop hover and mobile taps both use `welcomeCalTip()`. The layout knows the final
cell positions before the glyphs arrive. Only hit-test dated cells once the Welcome
facet reaches `hold`. For the exact calendars (`photoKey === 'ghcal'`), also wait for
`pDone` so the tile reveal and glyph fade have finished. The greeting runs independently.

## 2026-12-29: the figure has a body, and does things when clicked

The figure (`WFIG.scene`) has joints, and all of its movement goes through them. The old
two-angle arm (`it.wave`, `lay.waveS/E`, `updateWelcomeWave`) is gone.

- **Cells.** `buildWelcomeLayout()` tags each figure cell `me:[col,row]`; `facetItem` carries it over.
  `figRig()` assigns every cell to a body part from the grid and from `WFIG.scene.joints`. If the grid is
  ever redrawn, the column limits for the arms in `figRig` and the joints must follow it.
- **He is rigid, his joints are not.** Asked for by the user after a first, flowing version was rejected, and refined on
  2026-12-30 because he looked deformed in the twist. The bones are stiff: an arm turns at shoulder and elbow, a leg is a thigh and
  a shin of fixed length with the knee worked out from hip and foot (`kx` says which way it points; what does not go
  sideways comes towards the visitor). Only the flesh round a joint gives: `figLimb` / `figCell` carry the cells near
  an elbow, a knee, a hip or a shoulder along a short curve between the two bones, so no limb comes apart or shows a corner.
  His back bends as one curve round the belt (`FIG_SPINE`). His trunk turns inside its own outline (`figWarp`), which only gets
  narrower; shifting its rows sideways was what sheared him. Its last argument is how thick the thing is (trunk 0.54 of its width, head
  0.82): with one value for both, his head became a plank as soon as he turned. A foot turns about its own middle row by row (`q.fm`)
  for the same reason. A raised arm lifts its shoulder a little, and with his arms away from him his
  jacket has a waist. Nothing else stretches or squashes. His hands keep their shape: open hands,
  fingers and a V at the eyes were all rejected.
- **Poses.** `figPose(R,P)` turns a few named numbers (listed above the function) into positions. All are 0
  at rest, so an empty pose is exactly the assembled picture. For both dances and cursor poses, `figArmRows` indexes
  the final arm positions by height. `figArmShade` dims only body glyphs within one cell of arm ink, keeping at least
  18% opacity. Erasing neighbouring cells or masking an entire arm bone left a black outline across the shirt.
  Turned to walk (`side`), the trunk and the nearer leg also dim what is behind them. Later numbers: `cf` bends him towards the
  visitor (the bows and the twist), `hn` turns his head, `Lp` / `Rp` tip a foot.
- **At rest nothing may differ.** The curves are measured against his resting shape, so `figPose(R,{})` returns the picture itself
  (checked: 5e-7 units). Anything new has to be 0 at rest too, or he jumps when a move begins and ends.
- **Moves are key poses.** `figKeys(K,t)` plays `[second, seconds the move takes, pose, easing]` (`figSnap` unless given): he snaps into a pose
  (0.1 to 0.2 s, a hair too far, `figSnap`) and holds it. `figMir()` gives the same pose on the other side. Do not go
  back to sine-driven bodies; the holds are what gives him character.
- **Greeting.** `figWave()`: arm up, forearm up, then the forearm ticks from side to side (`figTick`) with his head tipped
  over. `WAVE_STYLES` holds swing, speed, number of swings, height. Two swings, 1.8 s in all since 2027-01-02 (3.3 s was too long). Still once per page session
  (`welcome.wavePlayed`); clicking him also counts as greeted.
- **Clicks.** The figure is a button of the main facet (`kind:'me'`, `figClick()`). `FIG_FX` holds four click dances:
  twist (*Pulp Fiction*: twist down in steps and up, thumb a lift both ways, sink waving goodbye, and up again as a robot), pop (he blows up and
  bursts), fever (disco pointing, a glance to either side, a turn in two jerks) and flip (somersault, both hands up,
  two head tilts, then a bow to the viewer's right and another to the left). Each bow ends with a little nod
  before he straightens. `figMir()` mirrors the same poses for the second bow. The flip lasts 5.23 s. Only the
  jump rotates the whole figure. `hello` is the plain one-armed greeting, kept only for the small Thomas.
  Rejected by the user and removed: a swell through his body, slices jumping sideways / standing there twice, a wave with
  both arms, turning into a heart, running out like sand. The first click after a load is always the twist (`FIG_FIRST`); after
  the first round the order is shuffled, and none repeats before all have played. A dance always plays to its end:
  clicks during one do nothing (asked for 2027-01-02, a quick second click used to cut it off). Only the greeting he gives by himself makes way
  for a click, blending from the current pose over `FIG_BLEND` ms.
- **The robot** closes the twist. Redone 2027-01-02: bent by `figPose` his arms went round like hoses and his jacket got a waist, and the
  user wanted him blocky. He now has a second body for it, `figBlock(R,P,o)`: the same characters as 15 stiff boxes (`FIG_BOX`: rows, width,
  depth) with a seam between them (`FIG_SEAM`). Every row is spread to the width of its box (`figBoxes`, worked out once per rig). Limbs turn about
  the middle of a square joint, so elbows are corners. A box that turns shows its front and a darker side (`figFace`), and the rim of each box is
  a little lighter. A lifted knee shortens the thigh only. It takes the pose numbers of `figPose` except `hr`, `nx`, `ny`, `cf`, `side` and
  the whole-body ones. `P.bk` (0..1) locks the boxes one after the other from the feet up; 0 is `figPose` alone, so he starts and ends as himself.
- **The robot's moves.** Jacked up out of the crouch in clicks while he locks, the head checks both ways, the arms go up one at a time and change
  over with the chest turning under a still head, four marching steps, then the classic robot arm (asked for): an elbow stays level and the
  forearm drops off it and swings like a pendulum (`swing`), one side and then the other. Then his power goes: both forearms drop, he sinks, and is
  himself again. One part moves at a time. Use `figGear` (one speed, dead stop) or `figCog` (the same in three notches), never `figSnap`: the
  springy overshoot spoils a machine. `D1..E1`, `D2..E2` and `D3..E3` last a whole number of half swings plus a quarter, so the forearm is caught
  exactly at the bottom; keep that when changing `W` or the lengths, or it jumps. The twist lasts 17.2 s.
- **The disco ball** (`disco`, `updateDisco`) belongs to `fever`. It falls in from above the screen on a chain, is caught,
  bounces, swings, starts to turn; the lights flicker on and he dances (`DISCO_WAIT`, 2.05 s; he starts when it lands
  and then waits, hands on hips; the small Thomas skips that wait through `lead`). When the dance ends or the page turns, it is reeled in.
  - Works in any window: `discoTopAt()` finds the top edge of the screen through the camera each frame, and `discoPlace()`
    hangs it above the greeting, or beside him when there is no room there (zoomed in). The side is settled once per visit.
  - The ball is a weight on a chain of length `L` (gravity, bounce when taut); the slack chain is only drawn, not simulated.
  - `discoWall()` turns the white halftone spots with the ball behind the whole page. Thomas and the text
    keep their normal colours. Draw the wall before the calendar and glyphs with depth writes off.
    Depth alone failed because his limbs can turn farther back than the wall and the ASCII strokes have holes.
  - `disco.cover` references the Welcome cells, navigation, typed greeting and banner. Each visible cell
    covers the dots with a background square at its final position and opacity. His squares overlap slightly
    (1.2 times the glyph scale) to span the taller row pitch. Keep gaps between his limbs and between letters open.
    Run this after the pose and text updates in both layouts. Skip the cover once the page hands its glyphs away.
  - The chain is typed: links seen from the front `( )` and from the side `|`, in turn (`DISCO_LINK` is the pitch).
  - Only the mirrors and chain use `acquireGlyph`. `discoDrop()` returns those glyphs and disposes the
    separate instanced wall, including its material and geometry. No extra portrait glyphs are needed.
- **He leaves and comes back himself.** When the page turns, his characters become the small Thomas instead of new text, and
  on the way back `figure.wait` keeps his place empty until the small one has landed in it (clicks do nothing until then).
  Both must stay the same picture: a change to `WFIG.scene`, its grid or `figRig` also changes the small one. See `small-thomas.md`.
  He reads the dances off a second rig of eleven joints; `figRig(..., true)` leaves the flesh round the joints out there, or his limbs would come out short.
- **Pop** switches arm shading off (`R.cover=false`) while the cells move independently.
- **Checking a dance.** Evaluate the block from `figS` to `FIG_FIRST` on an empty page and draw 40 moments of it
  side by side on a canvas; poses that do not read as a still do not read in motion.
- **Adding one.** An entry `{s, joints, go(R,t,o)}` in `FIG_FX` plus its name in `FIG_FIRST`. It must start and end at
  rest; `figRest()` then puts back exact positions, characters and colours. Everything uses the figure's own 1,120
  characters, so the glyph budget is untouched.
- **Limits.** There are about 1.4 layout units between his head and the greeting and about 7 to either column.
- Hover (desktop only): the pointer changes, and he goes for the cursor (next section). No tooltip. With reduced motion
  a click only plays the greeting. The classic headshot has no joints and plays only pop.
- On every other page he lives on as a small character (`small-thomas.md`), who borrows the dances marked `joints:true`:
  a new one of those works there as well, and `lead` is the waiting time he skips.
- Leaving the page mid-effect is safe: `updateFigure()` lets go as soon as the facet is not in `hold`, and the page
  change starts from wherever his characters are.

## 2026-12-29: he catches the cursor

Desktop with a mouse only; off with reduced motion and for the classic headshot. Code: `HE CATCHES THE CURSOR` in
`index.html` (`cat*` / `CAT_*`), right after the figure. Largely rewritten on 2026-12-30: a smaller space, a real walk, several ways to
begin, a firm grip one time in four, and more lift. On 2026-12-31 how he moves was gone through frame by frame: the walk, which way he stands
and looks, the tug of war, and what he does with the cursor while nobody pulls.

- **He stands and looks towards what he is doing.** Until 2026-12-31 he did nearly everything square to the front, face to the visitor, and
  that, more than any single pose, made him look like a cut-out. Now every state in `catPose()` sets `turn` (his body, eased in `cat.fs.side`)
  and `eye` (a point he looks at, eased in `cat.fs.yaw` / `pit`; `null` is the visitor, `undefined` straight ahead). Set both in a new state. The jokes hang
  on the glances to the visitor: before a sneak, in the middle of a tug, after a miss.

- **Where (`catZone`).** Only under the greeting: from the left edge of the H to its full stop (`lay.titleX`), from the top of the letters
  down to his feet. Anywhere else he leaves it alone, except for the lasso and the calling over (next section). Once the cursor is in, it may stray half a unit. A grab that has
  begun is finished. The page sways with the mouse, so a cursor on the very edge can fall either side of it.
- **Nothing comes twice in a row.** Whatever can happen in more than one way is drawn from a bag (`catDraw(name, list)`): all of the list
  comes before any returns. Add variety by adding to a list, not with another `Math.random()`.
- **An arm that goes out for the cursor always ends in a snatch.** The old `reach` (a hand held out that did not grab) felt wrong and
  is gone. While he does not mean to grab, his arms stay with him. The ways to begin (`CAT_HOW`):
  - `ready`: knees bent, hands up, weight from foot to foot. `quick`: no warning.
  - `cool` (twice in the list): he pretends not to care in one of the `CAT_COOL` poses (hands on hips, arms folded, his watch, hands in his
    pockets, scratching his head, hand on chin), looking away with a side glance now and then, and then suddenly snatches (`cat.sudden`, the
    fastest one).
  - `sneak`: a hand creeps up behind it. When the cursor is out of reach he first tiptoes to it, hunched, paws up (`creep`). If it moves (more than
    140 px/s) he freezes and studies the ceiling, hands behind his back (`freeze`), and creeps on when it is still again. After three of
    those, or 3.2 s in one, he drops the act and simply goes for it, so a restless mouse cannot keep him there. `clap`: both hands. `fake`: a dummy or two first, with the body, not the arm.
- **The snatch.** `wind` (the fist goes back and down, weight on the far foot), `snatch` (the shoulder leads, the fist whips to where the cursor is
  about to be), then it comes back in an arc into the hold. Quick passes are misses; after three in a row he puts his hands on his hips.
- **Two hands on it, always, while it moves** (2027-01-02). The second hand follows right behind the snatching one. Only when the mouse has
  been still for a second (`cat.quiet`) may one hand leave it, for an act; any move over 90 px/s or a pull brings it back. Two
  fists with a spring each drift apart, so `catBoth` locks the second behind the first as the very last step, after springs and gait (`cat.fs.lock`). When he lets go, what the
  lock had added goes into the pose (`cat.both2`), or the hand jumps. Before, he held it with one hand in a third to all of the frames and changed up to 14 times in 7 seconds.
- **With it in his hand, while nobody pulls** (`CAT_PLAY`, one per catch from the `play` bag, `cat.show`): he turns it over like a jeweller
  (`look`), lifts it like a cup, sings into it, conducts, fences, shakes it and listens whether it is broken, combs his hair, or takes a call on it,
  which is for you (`phone` always ends with him holding it out). An act is a function of time that gives both hands, the
  turn, where he looks and how the cursor is turned in his fist (`tw`, degrees). A pull fades the act out and the tug in, so either can start at any moment.
- **Pulling is a tug of war**, side on. He leans away from the pull with both arms long, as the rope would be (`l` in `held`), his feet set
  wide, heaves about once a second, and between heaves runs on the spot when it gets the better of him (`cat.scr`) or digs his heels in
  (`cat.dig`, firm). Standing square to the front with bent arms, as before, never looked like pulling. He is dragged skidding across the floor. Worn out he staggers back and shrugs, stamps his foot, or dusts off his hands (`CAT_LOOSE`); after a hard pull he falls flat.
- **One catch in four is firm** (`cat.firm`, the `grip` bag, so exactly one in each four). He digs in with wide feet and
  both hands at once, tires at 0.28 of the usual rate, is hardly dragged, and only a much harder yank tears it away (3.6 against 2.4 lengths).
- **Lifted, he goes along** (`hang`). Every catch can do it: pull the cursor above his reach (`CAT_TOP`) and he hangs from it by both hands, up
  to 2.5 units off the floor (3.3 when firm). He follows the mouse, turns the way he is pulled, swings like a pendulum (`cat.phi`) with his legs trailing (`cat.psi`), kicks,
  and in the end lets go with both. `cat.hangS` is how long he lasts (2.3 to 3.8 s, 5.5 firm). Lower him to the floor in time and he still has
  the cursor (`hang` to `held`). `catReleaseLift` lets go with the speed he had, so he can be thrown. A click still takes priority.
- **The greeting fades behind him.** Up there he is in front of it, so its letters dim where his cells are (`figOver`, `figClear`) and
  come back with him. It works for the typed greeting and for the one laid out as items on a return visit
  (`figure.title`); `figRest` puts the opacities back.
- **Touchdown.** Only `catLand` chooses a landing, so an interrupted catch before lift-off doesn't spend one.
  `CAT_LAND` has a kneel with a victory pose, a seated bounce with a dazed recovery, and a stagger (`reel`).
  `pf_last_landing` in session storage remembers the last across refreshes in the same tab.
- **The leap.** About one try in five, at no moment you could guess: `catDares()` goes through `CAT_DARE`, the chance per try since the
  last leap (never more than eight tries apart).
  He backs off a few steps (`back`). On some dives he briefly straightens and drops his hands as if giving up
  (`cat.feint`). Either way he dips sharply (`crouch`), kicks up his trailing foot and throws himself at it
  (`leap`). `catPlan()` picks lean, arm and place so that his fist meets the cursor at time `T`; a cursor that stays put is always caught, one that
  runs off is not. With it he slides on, hops up and holds it (`rise`, then `held`); without it he lies there, looks up, drops his head and gets
  up with his hands on his hips (`flop`). He lands on his belly; a hard fall out of a tug (`fall`) ends on his back. In the air his height
  and roll are set exactly, not eased; `catTrunk` undoes the roll, so `catArm` works lying down too. To see it every time while testing,
  make `catDares` return true.
- **Direction.** Crossing him during the backstep, crouch or wind-up makes him choose the other hand and aim again.
  At takeoff `catPlan` uses the current cursor position and limits his travel to the space between him and the target.
  If there is no room he returns to ready. Once launched he can miss. Prediction is reserved for the short snatch and cannot reverse sides.
- **He walks, he does not shuffle.** For more than 0.8 units he turns to where he is going (`cat.fs.side`, up to `FIG_SIDE` radians) and
  walks (`catWalk`); a smaller step he takes sideways. What made the first version look odd, and must not come back:
  - *He slid off before he had turned.* `catWalk` keeps him nearly in place until he faces his way. `catWalk`'s last argument is how he
    should stand when he gets there; the last steps turn him into it.
  - *He started and stopped dead.* Speed now builds up and runs out (15 and 26 units/s²; braking follows the distance left). A walk that is cut
    short goes through `catCoast()`, never `cat.bv=0`.
  - *Tiny quick steps* (0.31 s). A step takes 0.34 to 0.56 s, longer when he goes slowly, and is as long as his speed needs. Creeping has its own: 0.62 s, knees high.
  - *Feet like stamps.* A foot lands on its heel and leaves over its toe (`tip`). `catFeet` keeps it planted while the other swings
    through (it slides less than 0.02 units) and lands ahead of him, the last one where he will stand. That cap on the landing place only holds while the goal is ahead of
    him; when he turned round mid-walk it threw the foot forward.
  - Everything that depends on the direction uses the smooth `face`, not the sign of `side`, or it flips as he turns through the front.

  A foot's landing place is eased (`o.to`), because a walk can be cut short at any moment; set directly, the foot jumped by up to 3.6 units.
  `catGait` lays the rest over the pose: hips dip when the feet are apart, free arms swing against the legs with a bent elbow in front, chest
  and hips turn against each other, he leans into the start and back at the stop, and his head stays level. When he leaves the floor (`off`), what the gait
  had added (`cat.add`) moves into the pose, or it would vanish in one frame.
- **The real cursor cannot be moved or held by a page.** It is only hidden (`html.cat-held`), and `#cat-cur` is drawn in his
  fist, tilted with him when he swings. The mouse keeps moving the real one. Pointer lock would hold it for real, but needs a click first and shows the browser's
  "press Esc" notice, so it is not used. The drawn arrow is the standard Windows one (black on a Mac); a visitor's own
  cursor theme or size cannot be read.
- **The pull is an elastic** (`catTug`) from `cat.gx, cat.gy` to the real cursor. That point creeps after the cursor (1.3 s, firm 2 s), so only a
  hand that keeps moving keeps pulling; at the window's edge, where the mouse has no room left, it stays put and the elastic stays tight.
  `catPull()` is the length at which he gives it all: 27% of the window's width, less where the window ends soon in that direction.
  The window limits how far one can pull, so resistance is made of time, not of more px. Seconds until he loses it, measured at 1440x810 with a
  steady pull sideways:

  | px/s | usual | firm |
  |---|---|---|
  | 250 | 4.3 | 8.4 |
  | 600 | 2.2 | 5.1 |
  | 4000 | 1.0 | 3.3 |
- **Tuning.** The `cat.grip` line in `held` is how fast he tires (pull, shaking, the mouse at the window's edge; left alone he recovers a little); the `over` line how
  easily and how fast he is dragged; `CAT_ROOM` how far; `cat.peak>1.25` when it ends in a fall; `cat.bored` (4.2 to 5.7 s) when he gives it
  back by himself, held out or flicked away (`cat.exit`); `CAT_W` how quick he is per state. `catRest()` is the pause before he tries again; it grows a little with every catch.
- **Never a trap.** `catDrop()` gives the real cursor back at once: page change, the pointer out of the window, the window
  loses focus, and a timer (14 s, firm 20 s) in case drawing stops. He tires quickly after 8 s of holding (firm 12 s) whatever the mouse does; the longest
  hold in random testing was 14 s. Keep every new way out of Welcome covered by `catDrop`.
- **While he has it** nothing under the hidden cursor reacts: `catMove()` swallows the moves and the CSS takes pointer events off
  everything but the canvas, so crossing the music bar neither lights it up nor frees the cursor. `catDown()` turns a press into
  a click on him: he lets go and, with the left button, dances. Dances and the greeting always come first (`figStart` resets him).
- **Movement.** `catPose()` only says where each number of the pose should go; `catEase()` (a critically damped spring) takes it there.
  Set targets, never `cat.P` itself, or he jumps. His place on the floor is `cat.bx`; the click area moves with it.
- **Arms are places, not angles** (`Lhx Lhy` the fist, `Le` the elbow's side; `catArm`, `catElbow`, handed to `figPose` as `LA` / `RA` by `catBones`). With shoulder and
  elbow angles the fist was flung up to 5 units in one frame whenever the elbow changed sides.
  Key poses may still use `r` and `f`; `catTurned` converts them. `catArm` undoes the trunk pose first, so set the trunk before the arms.
  With the fist close to its shoulder the elbow has no fixed side: it used to jump by up to 3.5 units in one frame there. `catElbow` now lets it hang
  when the two are closer than 1.25 units, and `catBones` eases it as well (`cat.el`). Fists stay above the floor (0.5), or he pops up as he falls.
- **Checking.** Dispatch `pointermove` events with `pointerType:'mouse'` on the canvas and step the clock. To see one way of beginning every
  time, leave only that one in `CAT_HOW`, or fill a bag: `cat.bags.how`, `.play`, `.cool`, `.loose`, `.land`; for a firm catch `cat.bags.grip=['firm']`.
  Worth the trouble: Playwright with Edge (`channel:'msedge'`, it draws on the real graphics card), a script that replaces `performance.now` and
  `requestAnimationFrame` with a clock you step yourself, and 16 to 24 moments of one action side by side on a sheet. Most of what was wrong
  showed on such a sheet and nowhere else.
  After any change also run a random mouse for a few minutes and look at how far the parts move between two frames at 60 fps, how long he keeps
  the cursor, and that he returns exactly to his resting place, or the page never stops drawing him. On 2026-12-31 (26 000 frames): a snatching
  hand 2.2 units, any other arm 1.3, a head 0.85 (falling), a foot 0.8, the longest hold 13 s, back to rest exactly. Also turn the page in the
  middle of a tug, a leap and an act. How the pull feels can only be judged with a real mouse.

## 2027-01-02: the lasso, and "come closer"

So that visitors find out about the cursor game before they click into a section. Same conditions as the catching (desktop with a mouse, no
reduced motion). Code: `THE LASSO` in `index.html` (`las*` / `LAS_*`), and the states in `catPose()`.

- **When.** 0.3 s after the greeting, if the cursor is on the page, outside `catZone` and more than `LAS_NEAR` from him. Once per page load
  (`las.want`), and not if he has caught it before. A cursor that has not moved since ENTER was clicked counts too (`lasHave`).
- **Keep it quiet.** The first version (a thick rope of two wound strands, a coil, a big swing overhead, his whole weight in the throw) was "too
  rambunctious" and did not look like ASCII. He now stands still with one hand in his pocket, and only digs in (`hard` in `haul`) against a visitor who pulls back.
- **States.** `rope` (a hand to his back pocket, out with a loop), `twirl` (once round over his hand), `throw` (from the wrist), `noose` (drops over the cursor and tightens), `haul`
  (hand over hand), then `catTake`, and from there it is an ordinary catch. A miss is `whiff`; after two he gives up with `huff`. From wave to
  cursor in his hand takes about 6 s. The noose steers after a moving cursor in the first half of its flight only, so dodging works.
- **The rope is a line of text** (`lasType`), in the font of the headings and about their size: `~`, and where it is steep `(` and `)` in turn (`LAS_INK`). Tried and dropped:
  `-` and `|` (read as drawn lines, not characters), `/` and `\` (a diagonal became hatching), `o` and `%` (too heavy). Each character has its place **on the
  rope**, counted from the knot, so the characters travel into his hand as he pulls, and each covers what is behind it with a page-coloured tile.
- **How it hangs.** From the knot to his hand 24 points with weight (`lasSim`, Verlet; it pulls, never pushes, and is a little stiff so that it has no kinks). The loose end
  hangs from his hand and lies on the floor behind him, longer the more he has pulled in (`las.end`). About 60 characters at most, all released afterwards.
- **Once it is tight** the noose is drawn with the cursor, as brackets on either side of it (`catNoose`).
- **His elbow.** He takes the loop out with a long arm. If the arm is bent while the elbow changes sides, it flips over within a frame.
- **`cat.cur` is `'roped'`** while the noose has the cursor: the drawn cursor is on the rope and the real one is hidden. Nobody may get stuck: a press frees it at once,
  pulling away for long or hard slips it out of the noose, and there is a time limit. Leaving the window, a click on him and a page change end it as well.
- **Whatever interrupts him, the rope drops.** `updateLasso` sees that the state is no longer in `LAS_ON` and calls `lasFree`: it falls to the floor and its characters go out within
  a second. Do not clean up by hand in new states.
- **Come closer** (`CAT_LURE`, state `lure`). When the cursor has stayed out of his space for a long time he calls it over: one arm, both arms,
  hands round his mouth, or pointing at the spot in front of him. From a bag, so never the same twice in a row. The first comes after 13 to 30 s, later ones after longer and
  longer random waits, and after six he stops until the cursor has been with him. If it comes, he breaks off.

## 2026-12-29: columns are the site navigation

The two columns stay on screen on every page (`sideNav`, built once from acquired glyphs) and work as
lists. A row with a `+` has entries behind it: clicking it unfolds them in place (`sideRowClick`) and the
visitor stays on the page they are on. Only clicking an entry goes anywhere (`openEntry(k,i)`). Rows
without a list (Contact, Download CV) act at once. TIRED OF ME? opens a question instead (below). The rule is the same on every page.

- One row is open at a time across both columns: opening one closes the other; clicking it again folds it. On Welcome everything starts folded.
  After a page change only the row of the page on screen is open.
- The row whose list was opened by a click stays enlarged while the pointer moves down its entries
  (`sidePick`). It returns to normal size when the visitor clicks anywhere else, folds it, or changes page.
- The ABOUT ME heading is a button back to Welcome (`side-home`). It shows the pointer but does not light up.
- There is no scrollbar and no scrolling window: an open list shows all its entries. Scrolling was brought
  back once and then rejected; do not add it again.
- The screen-reader/keyboard twins in the rails follow (`railFold`: `hidden`, `aria-expanded`).
- Each glyph keeps only its offset within its row. `sideY()` works out where rows and entries stand
  every frame from `sideList[group]` (`u` unfolding, `open` row, `seen` current entry), so unfolding needs
  no rebuild. `sideAlpha()` lights entries one after the other and hides them before a row closes.
- The Welcome composition is fitted with a fixed width (41), so list contents never resize the page.
- There is no BACK TO WELCOME row and the headings are plain headings; see "Getting around" in
  `journey.md`. All scrollbar options are gone from the dev panel.

### TIRED OF ME? (2026-12-30)

The last row under ABOUT ME, on every page, is the only way into the fight with the small Thomas (`small-thomas.md`). A click turns its
letters one after the other into DOWN FOR A FIGHT? and ✓ YES and ✗ NO appear under it. YES calls `fgtCall()`, NO or another
click on the row turns it back.

- It is a row like the others with `k` = `DARE.page` (-3) and one line of entries, so unfolding, the space for it and closing the other
  open list come from `sideY`/`sideState`. `layDare` lays both texts from the same tiles: each one knows its place in the question
  (`ask`), and the tiles the longer text needs in addition stay hidden until then. `updateSideNav` moves them; the button's width follows.
- `dareClick('ask'|'yes'|'no')`; the current page's own list folds meanwhile and comes back. Keyboard twins in the left rail (`dareEls`).
- `dareAble`: not on phones (the fight needs a keyboard) and not with reduced motion. ✓ and ✗ are glyphs in `BTN_FONT`.

After a page change the commit banner's glyphs wait unseen at the banner; after the dive they fly in. Sections below about column
scrollbars, project rows and the project donor pool are history.

## 2026-11-30: Featured portfolio projects

The Welcome column and desktop rail show Case Studies followed by Chess Review,
Entropy Forge, DocuRAG, and Danish Wind Mapper. On phones, Welcome Details uses
the same four `PORTFOLIO_PROJECTS` records for its project cards.

## 2026-12-21: CV download

The DOWNLOAD CV row is the last one under PORTFOLIO (until 2026-12-30 under About Me). It uses CV_LINK and supports clicks, taps and Enter. Replace it by updating `pdfs/CV - Thomas Julsgaard.pdf`. The same file is available in Welcome, Experience and Contact through mobile Details and desktop panels.

## 2026-10-05: Chess Review repository traffic

Chess Review now displays only cumulative repository clones and views over its
entire recorded history, labeled Total GitHub clones / Total GitHub views, side by
side with tiny green SVG line graphs below, above the video
on desktop, in the mobile video dialog's footer, and in the
Welcome Details project card. These surfaces use `PORTFOLIO_PROJECTS.traffic` and
one shared formatter. The daily archive is separate from the contribution stats
pipeline and needs `TRAFFIC_TOKEN` with Administration read access on Chess-Review.

`loadProjectTraffic()` refreshes the public summary every minute while visible and
on tab return. Local preview reads its collected JSON; deployed pages read the raw
`Portfolio/main` file so bot commits can update the metric without a Pages build.
On network/API-data problems the last valid observation stays visible;
a first-run absence shows `--`. Fresh values enter glyph layouts on the next
project selection, preserving active donor transitions and playback. Full setup,
limitations, and archive semantics live in `docs/repository-traffic.md`.

## 2026-10-05: concise Chess Review and poster-first video

Chess Review's shared project record now carries a local video and thumbnail rather
than the old product screenshot. The concise description summarizes the repository
README's one-click Chess.com/Lichess reviews and local Stockfish analysis, followed
by the owner's 1,000+ active Chrome extension users figure. The screen frame develops into the
thumbnail with a small circular ASCII `#` play control; playback starts on click with
native controls. Closing, switching projects, or hiding the tab stops playback.
Every project's terrain repository button reads OPEN REPO; phone links use Open repo.
Project focus, donor handoff, calendar restoration, and other image/iframe surfaces
retain their existing lifecycle. See `docs/facets.md` for media and budget details.

## v96 - mobile Welcome framing and semantic companion

The phone scene preserves the assembled portrait, hero, mini-me, contribution calendar,
commit banner, and terrain-glyph project transition. Welcome is height-fit first on a
phone, allowing the wide authored side columns to remain part of the panorama instead of
shrinking all copy to a few pixels. The persistent mobile dock and horizontal swipe make
that wider scene navigable.

On taller portrait screens the project strip opens Details at the chosen article. The intro uses the greeting and portrait description from the shared body. The touch guide replaces its desktop scroll instructions. The full-screen project viewer keeps traffic below the media in portrait and alongside it in landscape.

The Details sheet is generated from the same `JOURNEY`, `PORTFOLIO_PROJECTS`, live
`GH_STATS`, CV/link targets, and section labels. It provides readable GitHub figures,
project cards/actions, and the full six-section index with native semantics. Do not add a
second mobile-only project or navigation dataset: update the shared source and, if a new
shape is introduced, extend `mobileRenderStop()` generically. Developed project previews
become a full-screen safe-area surface on mobile while the authored in-scene focus and
calendar restoration remain unchanged on both profiles.

## v95 - reliable project close and aligned project dossiers

Returning from project focus now completes the exact-calendar restoration. The close path
waits for every centre donor to settle at its saved identity target, then calls
`restartWelcomeCalendarPhoto()` to reset the retained tile set's reveal delays and the
calendar glyphs' dissolve delays. This clears the stale `pDone` state that previously left
only contribution-cell glyphs visible after closing a project. The commit banner restarts
after the calendar has been re-armed.

The PORTFOLIO scroll window treats every visibly fading row as interactive: `b.shown`
follows `welcomeScrollAlpha()>0.001`, matching the rendered visibility threshold instead
of dropping input at 55% opacity.

Focused dossiers now wrap prose within 15.8 units and centre its visible bounding box by
the widest line while retaining one left edge for every line. They share a preview top of
`3.10` and an action-row top of `-6.90`; titles remain independently centred. This keeps
copy, screenshots, interactive previews, and both stencil actions in the same positions
across all five projects; DocuRAG carries the new concise Karpathy-inspired description.

Danish Wind Mapper develops into the lightweight local map preview, eliminating the 11 MB
first-open fetch; `TRY IT OUT` still opens the full Pages project. The preview's terrain
frame now dissolves uniformly through `projectFrame`, while its inner ASCII art keeps the
tile-like shuffled handoff. Real-data validation leaves 7,832 glyphs spare after the 3,437
Welcome claims and the 1,999-item maximum project layout.

## v94 - centred project titles and production author controls

Focused project dossiers keep their centred stage and shared left edge for every prose
line, while the stencil project title is centred independently across the frame. The body
therefore retains the approved left-aligned editorial rhythm without pulling the overall
composition away from the middle.

The public HTML no longer includes launch buttons for either Dev Tools or the ASCII
Generator. Their hidden panels and bindings remain in source so the captured production
profile can continue to initialise the scene and the authoring tools can be restored for
future tuning without rebuilding either subsystem.

## v93 - project close and action alignment

The focused project's assembled X now uses the same explicit top-right anchor for
both its glyph and hit target. The action row is raised by `0.55` layout units, so
`TRY IT OUT` and `OPEN REPOSITORY` sit comfortably above the dossier's lower frame.

## v92 - consistent project calls to action and tighter editorial layout

Every PORTFOLIO project now exposes the same primary label, `TRY IT OUT`, beside `OPEN
REPOSITORY`. The focused dossier is left-aligned from title through prose, and its developed
surface begins directly after the copy rather than at one fixed low position. The screen
top is clamped between `1.45` and `3.10`, keeping the composition compact without colliding
with DocuRAG's longer text or the bottom action row.

Entropy Forge and DocuRAG now develop into the supplied screenshots, joining Chess Review
on the retained still-image path. The surface border is gone. Danish Wind Mapper remains a
rebased interactive iframe, but its URL is pinned to the current dark-controls Pages build
(`9291673`) and fetched without the browser HTTP cache before normal in-session retention.

## v91 - project dossiers replace default previews

Opening a PORTFOLIO project now reveals a fuller editorial dossier with explicit
terrain-built actions. Each project gets a context-specific primary button plus OPEN
REPOSITORY; the buttons are made by the same punched-out stencil helper as Piano's PLAY
and Contact's SEND. The supplied long-form copy is preserved with paragraph spacing,
including brighter Search and Ask sections in DocuRAG.

Previews are now selective. Entropy Forge and DocuRAG remain text-only and open their
Pages deployments in a new tab only when requested. Chess Review develops into the
supplied product screenshot rather than a simulated analyzer. Danish Wind Mapper and
Bitcoin Miningame retain their interactive GitHub Pages experiences, but all three
developed surfaces are approximately 24% narrower (`14.8 × 8.325` layout units). The
old projected action bar is gone; the project-stage stencil buttons remain visible
below the screenshot or interactive surface.

## v90 - GitHub Pages for Wind and Bitcoin

Danish Wind Mapper and Bitcoin Miningame are now deployed alongside Entropy Forge
and DocuRAG on GitHub Pages. Their project records fetch the concrete generated HTML
file from the Pages origin, rebase it to that file's Pages directory, and retain the
existing sandboxed `srcdoc` lifecycle. The full-screen icon now appears for these
two projects as well and opens each repository's clean Pages root. This changes only
hosting and launch targets: the project ASCII screens, develop timing, Wind's dark
first-load patch, iframe retention, and terrain-glyph budgets are unchanged.

## v89 - one-time greeting, immediate links, and larger identity frame

The default keyboard greeting is now a first-visit event per page session.
`dock()` records `welcomeVisited` and sets `welcomeTypeThisVisit` only for the first
Welcome arrival. `buildWelcomeLayout()` emits the temporary `typeTitle` spec during
that visit; every later arrival puts the same stencil title into `lay.items`, so it
assembles from terrain with the calendar, figure, and side groups. Live-stats rebuilds
during the first dock keep using that dock's typewriter presentation.

Side links no longer wait for the title clock. `updateWelcomeNav()` makes each button
actionable as soon as the main facet reaches `hold` and its row is visible. Project
selection follows the same rule in `showProjectStage()` and `updateWelcome()`. The
commit banner still uses `welcomeTitleDoneAt()` for its first-message pause, so its
first stream does not compete with the one-time typing animation.

The factory `WELCOME_SIZE` is `1.12` (the visual equivalent of roughly two normal
mouse-wheel zoom ticks from the former `0.90` frame). Project focus is deliberately
unchanged: `WPF_WELCOME_REF=0.90` normalizes `main.f` before `WPF_SCALE` and the
existing viewport caps are applied. Changing Welcome's identity size therefore does
not enlarge or clip an opened project.

## v88 - larger project focus, direct previews, and quicker edge fade

Focused project compositions are 25% larger than v87:
`WPF_SCALE=2.10` and `WPF_VIEW_FILL=0.94`. ABOUT ME and PORTFOLIO travel farther to
`WPF_SIDE_SHIFT=13.1`; keep `welcomeProjectSideDX()` as the single source for glyph
targets, buttons, scroll hit areas, and scrollbar art so interaction follows the
visual columns at every interpolation frame.

Side-list rows now fade over 0.55 of a row at both viewport boundaries. This is
deliberately faster than the old full-row blend so an outgoing project name is gone
before it reaches the PORTFOLIO heading. Fractional scrolling and the existing row
positions are unchanged.

Chess Review's ASCII screen and developed surface both start in the analysis view;
the Analyze-this-game landing page is gone. The preview follows the supplied desktop
reference with board/player clocks on the left and Old Soviet coach, moves, accuracy,
evaluation, and engine modules on the right. It uses the repository's Old Soviet SVG
rig and no coach selector or alternate persona. DocuRAG similarly skips login and
opens on its Search/Ask knowledge-mode chooser.

Project development now reveals the live surface as staggered tiles, matching the
visual grammar used when Journey ASCII covers develop into photos. Closing a surface
does not destroy its iframe; the same project's return reuses it, eliminating the
Danish Wind Mapper's white map reload border. A dark embed backdrop covers the first
load before the retained Folium surface is ready. Validated counts remain within the
real pool: Chess 861, Entropy 868, DocuRAG 676, Wind 870, Bitcoin 801; Wind is still
the largest current variant.

## v87 - source-faithful project previews

The five project ASCII screens now depict the first UI that replaces them rather
than an abstract system diagram: Chess Review's extension popup, Entropy Forge's
desktop rack, DocuRAG's login, the Danish wind map with its collapsed Data Filter,
and Bitcoin Miner's launch menu. Automatic development begins after 1,150 ms and
uses project-local 0.70 stagger / 0.80 tile-duration factors for a quicker morph.

The developed surface bar is consistent: OPEN REPOSITORY for every project (OPEN
REPO on Chess to make room for its additional GET EXTENSION action), plus a compact
full-screen/GitHub-Pages icon only for Entropy Forge and DocuRAG, the two records
with deployed Pages URLs. The former bar X was removed; the assembled X above the
screen still closes the complete project focus.

Entropy Forge and DocuRAG set `desktop:true`, giving their iframes a 1440x742
internal viewport sampled down at 0.5. Entropy therefore crosses its 1080px desktop
breakpoint and renders the three-column rack; DocuRAG keeps its desktop sidebar and
topbar. This also supplies a denser text raster before the scene homography scales
the surface.

DocuRAG's deployed HTML is fetched, rebased to its Pages root, and patched only at
the embed seam: the injected Preview badge is hidden, `#delete-chat-btn` is pinned
to the top-right and relabelled Close mode, and a capture listener routes it through
the app's existing Switch action. Search and Ask now return to the knowledge-base
mode chooser instead of deleting the active chat; Dashboard keeps its own matching
close path.

Danish Wind Mapper now loads the exact repository artifact requested by the owner:
`wind-asset-map/Interactive_wind_map_preview.html`. It is the full 11 MB Folium
document, rebased from raw GitHub content; the old representative local Leaflet
mock is no longer selected. Browser validation reached the real Data Filter and
6,987 Leaflet paths. Chess Review now starts on the repository's toolbar-popup UI
and its Analyze action opens a static walkthrough of the real modular analyzer,
driven by the existing real PGN positions and moves.

Budget validation against embedded `asciiData`: 13,268 terrain glyphs, 3,437 main
Welcome claims, and 870 records for the largest current project layout, leaving
8,961 spare.

## v86 - automatic project development and fluid navigation

Selected portfolio projects now read as assembled ASCII before developing into
their interactive surface automatically. `PROJECT_PREVIEW_DELAY=1700` begins only
after the focused project facet reaches `hold`, so terrain flight time never eats
the reading pause. Closing a developed surface sets `previewDismissed` for the
current selection; it restores the ASCII screen without immediately reopening it.
Selecting another project clears that suppression. The old OPEN PROJECT / VIEW
CODE row and the proof, language, stars, repository-type, and index bands are gone.
Every project stage now starts with its stencil title, concise explanation, and
then the 16:9 ASCII screen. ABOUT ME and PORTFOLIO move `10.5` layout units outward
while project focus is active.

Chess Review uses a self-contained `srcdoc` showcase generated from the real
preselected `CHESS_GAMES[0]` PGN. It recreates the extension's board, clocks,
review insight, move classifications, accuracy/estimated-rating cards, move list,
and evaluation graph without shipping Stockfish or requiring another host. Its
evaluation/classification values are intentionally precomputed presentation data;
the game positions and SAN sequence are real. Danish wind mapper no longer fetches
and parses the multi-megabyte upstream preview. It uses a lightweight local map
surface with representative coordinates from the project data, capacity filtering,
pan/zoom, and an SVG fallback beneath Leaflet, preventing the former white screen.

Welcome's two in-scene lists now scroll fractionally instead of rounding to whole
rows. Wheel deltas are scaled by `WELCOME_SCROLL_WHEEL=0.0035`; row targets and
opacity interpolate continuously at the viewport edges. The GitHub calendar month
labels are anchored to actual first-of-month cells and laid out with a running
collision boundary, so adjacent labels such as Jul/Aug cannot overlap.

## v85 - centred project-focus composition

Selecting a Welcome project no longer appends its stage beyond PORTFOLIO. The
project facet shares the main Welcome anchor and camera-facing plane, scales up to
`main.f * WPF_SCALE` (`1.68`), and replaces the identity spine on the visual axis.
`WPF_VIEW_FILL=0.84` caps both axes against the real docked FOV/aspect so saved
Welcome-size preferences cannot clip it. ABOUT ME and
PORTFOLIO remain live while sliding `8.5` layout units outward over
`WPF_SIDE_MS=320`; their row/button/scrollbar hit geometry follows the same offset,
so the project stage is never made smaller by including those rails in its fit.
The selected project row stays brighter while the focus state is active.

The stage is assembled primarily by glyphs already holding the greeting, seated
figure, and GitHub calendar. `buildWelcomeLayout()` tags those terrain-owned records
as `welcomePart:'center'`, while the independent keyboard-title proxies join the
same donor list after the greeting gate. On selection, current donor positions and
the selected project's normalized targets are both sorted in reading order; donors
are spread evenly across the full target list to avoid a directional clump. Their
target indices are omitted from the project facet's own configuration, so the
reserved project owners supply only the shortfall. This is a real retargeting of
the visible Welcome glyphs, not a crossfade between two complete cards.

The rails begin moving first (`WPF_LEAD=190`), then the donor and supplemental
records assemble together. Switching projects retargets both sets from their
current positions while the rails stay out. The projected live surface now
dissolves both ordinary project items and external Welcome donors tagged
`projectScreen`.

Closing with X or Escape reverses every donor to its saved identity target and
slides both rails home. The project facet must release with handoff enabled
(`facetOut(PF, now, false)`): because the stage is now centred inside the main
Welcome corridor, sending its supplemental owners directly home would visibly
repopulate the portrait through the restored calendar/figure. The active main
facet receives them through its existing absorb records instead. The calendar
develop and commit banner restart only after the identity composition is exact
again. Looking away cancels the focus mapping before the normal facet lifecycle
takes over.

The terrain claim budget is unchanged: Welcome still claims 3,437 records and the
normalized project reserve still claims 1,836 of the real 13,268-glyph pool,
leaving 7,995 spare. Reused keyboard-title proxies do not add terrain claims.

## v84 - click-only projects, former greeting gate, quieter commit banner

Welcome project rows still brighten and swell on pointer hover or keyboard focus,
but neither interaction assembles the auxiliary project stage. A pointer click or
Enter is now the only way to select and display a project; clicking a project in
the fixed Portfolio rail remains an explicit selection and still carries it back
to Welcome.

At v84 the side-column hit targets stayed disabled until the final title glyph.
v89 retires that interaction gate: `welcomeTitleDoneAt()` now times only the commit
banner, while visible rows become actionable at facet `hold`.

`welcomeMessages()` is again limited to the four commit totals. The v81 README
description and repository-star messages are no longer displayed.

## v83 - featured projects assemble beside PORTFOLIO

The five PORTFOLIO rows are now live project selectors rather than quiet
placeholders. `PORTFOLIO_PROJECTS` is a curated object array shared by the in-scene
Welcome rows and the fixed right rail. Each record owns its label, repository,
launch targets, concise recruiter-facing copy, proof point, visual theme, and
fallback metadata. The stats workflow adds `GH_STATS.repos.featured`, filtered from
the already-fetched public repositories, so stars and primary language refresh
without putting a GitHub token in the browser.

Clicking or keyboard-activating a project assembles a second, world-stationary facet
to PORTFOLIO's right. It is deliberately **not** part of
`buildWelcomeLayout()` or the main facet's bounds: folding it into those bounds
would shrink the greeting, figure, calendar, and side columns. Instead, its anchor
is derived from the main facet's right edge after fit, and it keeps the same plane
orientation so drag-look, breathing drift, and zoom read exactly like the in-scene
chess board.

All five variants use the same `PROJECT_STAGE_W` / `PROJECT_STAGE_H`, 16:9 preview
rectangle, title/body/proof/meta positions, and OPEN PROJECT / VIEW CODE controls.
The largest variant reserves 1,836 terrain glyphs once. A new selection retargets
those records and restarts their assembly from wherever they currently are; the old
project visibly reorganizes into the new one without a size jump. The main Welcome
facet claims 3,437, so the real 13,268-glyph pool retains 7,995 spare.

Every project row still receives a unique `btnKind` (`wproject:<id>`); sharing one
kind would merge the rows' item groups and make one hover animate all five. Pointer
hover only highlights a row. Click/Enter selects it, a second keyboard Enter
activates the primary action, and Escape or the assembled X sends the stage home.

Explicit `OPEN PROJECT` actions open `#project-live`; hover never loads remote work.
Entropy Forge and DocuRAG use their GitHub Pages deployments. The Danish wind map
and Bitcoin miningame fetch their repository's standalone HTML only after launch,
insert the correct raw-directory `<base>`, and render it in a sandboxed `srcdoc`
iframe. Chess Review links to the shipped Chrome Web Store product. The live surface
is a fixed 720×405 DOM plane projected into the stage's 16:9 glyph screen with the
same four-corner homography as the chess board. It has no modal backdrop, remains
inside the world, and never pauses the portfolio music. Closing it rebuilds the
screen from the stage's glyphs; departure tears the iframe down.

The fixed PORTFOLIO rail routes a project click back to Welcome and preserves the
requested project through the flight, where this same stage assembles.

## v81 - one-shot greeting and animated banner reservation

The seated mini-me waves once per page session. `welcome.wavePlayed` becomes true
when the first raise/wiggle/lower sequence finishes and survives look-away,
reassembly, and later visits to Welcome; changing the Wave control deliberately
clears it so the chosen style can be previewed once.

The commit-banner reserve no longer disappears as soon as Welcome starts assembling.
`initBanner()` creates a `prepare` phase that flies every reserved terrain glyph from
its real home into a compact hidden strip below the calendar, fading only at the
destination. The existing title-aware pause and selectable banner motions begin
after that preparation. This removes the instantaneous central hole that previously
appeared ahead of the rest of the assembly.

`welcomeMessages()` also appends a compact `README:` line from the latest public
repository description and the total star count already present in
`GH_STATS.repos`. The stats workflow and JSON schema required no change.

## v80 - darker exact calendar default migration

The v76 factory promotion to **Exact · darker empty cells** (`html2`) did not
replace older browser state: `pf_welcome_cal` and `pf_user_defaults.welCalSelect`
could still restore **Exact (assembles, develops to image)** (`html`) after startup.
A one-time `pf_welcome_cal_default_rev` migration now promotes both existing values
to `html2`. Once migrated, later calendar selections and saved defaults remain
user-owned and persist normally.

## v79 - real project names and complete journey rails

The PORTFOLIO column no longer contains invented placeholder titles. Its text-only
future-project rows are Chess-Review, Entropy-forge, DocuRAG, Danish wind mapper,
and Bitcoin-miningame, sourced from the shared `PORTFOLIO_PROJECTS` array also used
by the fixed right rail. Case studies remains the live first portfolio destination.
With six authored rows in a four-row window, the existing in-scene scrollbar,
off-window opacity transition, wheel, track click, and drag behavior remain active.

Welcome is also the first live item on both fixed journey rails. The right rail adds
the same five text-only project rows beneath Case studies and uses a clipped,
faded-edge scroll viewport to make its additional content obvious.

## v78 - promoted defaults, optical heading width, and keyboard navigation

The project factory profile now uses Exact darker calendar cells, Center burst,
Bracketed centered headings, right-side Brackets `[=]`, and no About Me scrollbar.
Previously saved browser preferences still override factory values as intended.

Centered headings now use the widest actually rendered row in their own group rather
than the nine-unit maximum row allowance. This puts ABOUT ME over the visual center
of its compact five-row list instead of over unused space to its right.

At the settled Welcome stop, arrow keys select live section/CV rows with the normal
hover swell. Up/down move within a column, left/right switch columns, and Enter
activates the selected destination. Rebuilding or releasing Welcome clears the
selection.

## v77 - compact About column and direct scrollbar manipulation

The greeting sits 0.70 layout units higher above the figure. The ABOUT ME scrollbar
is now factory-off, matching the expanded five-row presentation. In that mode its
five live rows use an 18% smaller stencil cell and a
compressed per-group pitch, so EXPERIENCE through DOWNLOAD CV occupy the same
top-to-bottom span as the four-row PORTFOLIO viewport. `wsPitch` is layout metadata
and must be used for both the initial targets and `updateWelcomeNav()` motion.

Welcome scrollbars are now direct controls, not arrow-only decoration. Clicking a
track maps its facet-plane coordinate to the nearest scroll index; pressing and
dragging either track or thumb keeps updating that index and suppresses camera
drag-look until release. `wsBars.xs` stores every authored bar side so left, right,
and both-side variants share the same hit testing.

## v76 - optical centring and configurable headings / scrollbars / banner motion

The factory GitHub-calendar choice is now **Exact · darker empty cells** (`html2`). The
calendar and its commit banner shift 1.25 layout units right, which is the optical
midpoint between the deliberately asymmetric ABOUT ME and PORTFOLIO columns; the
figure and greeting remain on the camera axis.

Welcome settings now expose four heading treatments (quiet left, quiet centred,
centred stencil, and centred brackets), plus independent scrollbar design and
position controls. Scrollbars may sit right, left, or on both sides. **About Me
scrollbar** is factory-off as of v77; turning it on collapses ABOUT ME from all five
rows to the same four-row scroll window as Portfolio.
The per-group `wsVisible` count is now layout metadata and must be used by visibility,
hit-testing, target motion, wheel bounds, and thumb travel instead of assuming the
global four-row window.

Commit banner choices now include **Baseline rise**, **Orbital sweep**, and **Center
burst** alongside Stream, Scan, and Cascade. They reuse the same reserved terrain
pool, stencil messages, linger clock, and restore path; only per-cell delays and
Bezier origins/controls differ.

The post-Welcome journey rail is split by information architecture: Experience,
Education, Interests, and Contact live on the left as ABOUT ME destinations, while
Case studies lives on the right as PORTFOLIO. Hovering either side adds one shared
`peek` state so both label sets reveal together.

## v74 - quiet headings, scrollable columns, CV, and banner variants

ABOUT ME and PORTFOLIO are now small typeset labels with dim dotted rules, not stencil buttons, so they read as column headings rather than clickable choices. Each column is a four-row viewport with its own compact ASCII scrollbar. Wheel over a column or click its end characters to scroll; the rail, dot, and bracket designs are selectable in Welcome settings. Rows retain normal terrain ownership and handoff, while off-window rows are invisible/non-interactive. ABOUT ME includes the `DOWNLOAD CV` row described above. PORTFOLIO keeps Case studies live and includes named placeholders for future work.

The commit banner has three selectable motion grammars: **Stream** (the familiar lateral waterfall), **Scan** (centre-out with depth), and **Cascade** (stable row/column scatter from above). The Banner animation setting is persisted and can rebuild the active Welcome presentation immediately.

Welcome-to-processing handoff now begins at dock rather than during the entry flight, so the first assembled glyphs and the processed rendering arrive together.

## v72 - left-side scene framing and under-calendar commit stream

Welcome now assembles over the portrait's left side (`xf:-0.58, yf:0.82`) instead of near the middle. The authored content is unchanged in scale and structure, but `buildWelcomeLayout()` fixes its central spine at local `cx=0`; `welcomeLookQuat()` aims the camera horizontally at `faceCenter` for entry, arrival, and the docked facet. The figure therefore stays dead center while the portrait terrain remains visible around the entire composition. The Welcome bounds were validated against the embedded portrait: the waypoint lies inside the data bounds and the nearest real terrain glyph is 0.601 units away in XY.

The commit banner now emerges from a compact strip immediately under the calendar rather than recruiting visibly across the screen. Cells use a short under-baseline swoop before settling (`WB_FLY=360`, `WB_COL=14`); clearing reverses into that same hidden sink. The saved time becomes reading time (`WB_LINGER=4400`, `WB_GAP=700`). The first stat does not start until the facet is holding, the keyboard greeting has completely typed, and `WB_FIRST_PAUSE=480` ms has elapsed. Classic-title mode uses the hold time plus the same pause.

Deep reference for the first journey stop: the contribution calendar, the commit-ticker banner, the ASCII figure, the section-list nav, and the GitHub Actions stats pipeline. Read this before touching the welcome stop or data/stats.json plumbing.

## v71 — reference-led composition and an independent greeting

The welcome panorama now follows a wide, symmetrical composition: **"HI, I'M THOMAS." sits directly above the centred figure**, the GitHub calendar sits below the figure, and the commit stream remains below the calendar. Two generously separated side groups flank that central spine. **ABOUT ME** contains the live Experience, Education, Interests, and Contact journey links; **PORTFOLIO** contains the live Case studies link plus the deliberately non-interactive placeholder names PROJECT NORTH / PROJECT STATIC / PROJECT AFTERGLOW until real projects are supplied. Placeholder cells use luminance `0.58`, so they read quieter than the white live links. `buildWelcomeLayout()` owns the coordinates; the current main anchors are `leftX=-18`, `rightX=11.5`, `miTop=10.20`, `titleTop=13.05`, and `calDY=-1.35`. Its usual final recentre still converts the authored layout into the facet-local coordinate system.

The old v60 section rewrite is removed. Side-link stencil cells no longer carry per-item `nav`/`wd` launch metadata, do not land invisible, and do not fly a second time from their terrain homes. They are ordinary facet items and therefore assemble in the same `F_IN_MS` window as the calendar and figure. `updateWelcomeNav()` now only gates link hit-testing until the facet reaches `hold`; `b.nav` remains button metadata for hover styling and `departTo()` dispatch. The obsolete Section list delay/pace controls and defaults were deleted from the welcome dev panel.

The default title reveal is also no longer a terrain flight. `buildWelcomeTypeSpec()` records stencil-cell targets without adding them to `lay.items`; after the welcome facet reaches `hold`, `initWelcomeTypeTitle()` allocates fresh `'#'` proxies with `acquireGlyph()`. `updateWelcomeTitle()` reveals a complete stencil character per key (`WTW_KEY=105 ms`), pauses after `HI,` (`WTW_GAP=380 ms`), applies a short `WTW_POP=100 ms` key-pop, and moves a blinking seven-cell cursor. These proxies never belong to `textMeshes`, never claim portrait glyphs, and are detached with `releaseGlyph()` on look-away, departure, reassembly, or classic-title selection. The **Assemble (classic)** dev option still places the same title into `lay.items`, but both modes are fixed directly above the figure; the old title-position control was removed.

**Calendar variants (v64):** the dev panel's "GitHub calendar" dropdown gained `html2` ("Exact · darker empty cells") — identical to `html` (assembles, develops to the crisp Canvas2D image) except level-0 days use `CAL_DARK2[0]` `#151b23`, a neutral near-black instead of `CAL_DARK`'s green-tinted `#1c2b22`. Plumbing: `calPalDark()` picks the dark palette by `welcomeCal` (used by both `setImgColor`'s `{cal:n}` branch and `ghCalTexture`), `_ghTexKey` includes `welcomeCal` so switching variants rebuilds the texture, and every `welcomeCal==='html'` gate is now `'html'||'html2'`. Invert mode still uses `CAL_LIGHT` unchanged; factory default stays `blocks`.

**Welcome stop — live GitHub data (v53).** The first stop (`id:'welcome'`, flagged `github:true` in `JOURNEY`) assembles a one-view GitHub panorama out of the terrain instead of the generic title/body: the title **"Hi, I'm Thomas."**, a 1:1 recreation of the contribution calendar, a commit-ticker **banner**, and a small ASCII figure of me (the **mini-me**). It's built by `buildWelcomeLayout()` (returns the same `{items,w,h}` facet-layout shape as `buildStopLayout`/`buildCoverLayout`, so the existing facet machinery assembles/clears/restores it for free) plus calendar hit-test data (`calCells`) and the banner placement. `assembleStop` routes github stops through it (`hFit:1.0`), and everything only exists while docked here — leaving flies every glyph home into the face, so there is no separate model to cull. **Calendar**: `GH_STATS.calendar` (per-day `{date,count,level,weekday}`) laid into GitHub's grid (columns = weeks, rows Sun→Sat), one glyph per day coloured by `contributionLevel` via `CAL_DARK`/`CAL_LIGHT` (invert-aware, passed to `setImgColor` as `L={cal:n}`), month labels along the top and Mon/Wed/Fri labels on the left; hovering a cell raycasts to the facet plane (`welcomeCalTip`) and shows a GitHub-style tooltip (`#cal-tip`, "N contributions on Mon D, YYYY"). **Mini-me / welcome figure (v54)**: two selectable characters, config in `WFIG` (grid + display pitch `cw/ch/s` + optional `wave` descriptor), chosen by `welcomeFigure` (`'scene'` default | `'classic'`, dev panel ▸ "Welcome figure", persisted in `localStorage.pf_welcome_figure`; live-rebuilds if docked). `'scene'` = `MINIME2`, a **26×66 = 1120-glyph seated full-body figure** downsampled offline from a second Grainrad export (Downloads `ascii-scene (7).html`, 12,719 glyphs; scratchpad `gen_minime.py` box-averages luminance, ramp `' .:-=+*#%@'`, rows chosen to preserve on-screen aspect at the display pitch). `'classic'` = the original `MINIME` 30×48 headshot. Both render as gray image cells (`L=0..1`) like a cover, placed left of the calendar stack. **Greeting wave** (historical, replaced by the jointed figure at the top of this file; scene figure only, whole-arm since v65): the ENTIRE viewer-left arm is flagged in the layout as a two-segment limb — `WFIG.scene.wave.up` is the upper-arm grid box (`it.wave=1`, ~34 cells) and `wave.lo` the forearm+hand boxes (`it.wave=2`, ~67 cells; col 5 is the `.` torso separator and stays put, as do the lap-edge dots the old hand-only box used to drag along). Once the facet settles (`state==='hold'`) `updateWelcomeWave` drives forward kinematics in layout space: the upper arm rotates about the shoulder pivot (`sc,sr` → `lay.waveS`) by `b1·envelope`, the forearm+hand about the elbow (`ec,er` → `lay.waveE`, itself carried by the shoulder rotation) by `(b1+b2)·envelope` plus the wiggle — a raise, a ~1 s side-to-side wiggle, a lower, then a few seconds at rest, looped per the `WAVE_STYLES` profile. `welcomeWaveEnv`/`welcomeWaveWig` split the old single-angle profile into the raise/fall envelope and the oscillation; the style amps were tuned for the old short wrist lever, so `WAVE_WIGK` (0.55) scales them down globally, `WAVE_ARMSHARE` (0.35) bleeds a fraction of the wiggle into the upper arm so the whole limb sways, and the forearm samples the wiggle `WAVE_LAG` (110 ms) behind — a slight whip that reads as a loose natural wave. At angles 0 every glyph sits byte-exact on its settled `to`. `b1=-0.5,b2=-1.9` were validated against the real grid (scratchpad `arm_check.py`): the raised hand sits beside the head, below its top, and clears the section-nav column (right edge at `miX0−2.0`) even at peak wiggle (~0.06 momentary kiss on the longest label's edge). `welcome.waveItems` caches the flagged items per dock, reset in `releaseWelcome`/`assembleStop`. The classic figure has `wave:null` (static). To swap either figure regenerate its grid from the source export with `gen_minime.py`; the wave boxes/pivots are grid-coordinate constants in `WFIG` and must be re-checked against the new grid. **Section list (v60)**: a clickable menu of the OTHER five stops (welcome excluded), hung as a column left of the figure — each stop's rail label rendered in `BTN_FONT` stencil bitmaps (v61 removed the plain-text "SECTIONS" header and renumbered the nav waves 0-based) as *positive* letters made of `'#'` glyphs (the inverse of the punched-out buttons; the font gained C T U X for the labels). The labels are ordinary layout items (pass 2/3, absorb, handoff, restore all free) but flagged `nav:k`/`wd`, and they land **invisible** during the facet assembly (extras-style fade in `updateFacet`'s dirIn path — so nothing sits still in the corridor); once the facet settles, `updateWelcomeNav` writes them in banner-style — glyphs re-launched from their terrain homes into the letters, swept L→R per label (`wd`), one wave (`nav` index) at a time: `WNAV_DELAY` after `holdT0`, `WNAV_STEP` apart (dev panel ▸ Welcome Stop ▸ "Section list delay"/"pace", `pf_user_defaults` keys `welNavDelay`/`welNavStep`, read live at wave-launch so slider moves affect pending waves; look-away/back replays the whole sequence — detected by `F.t0` changing, which resets the per-item/per-button `shown`/write flags). Each label registers a `nav` hit rect in `lay.btns` (`data` = its STOPS index): hover pins it bright and **swells it ~1.13× about its own centre** (`b.sc` smoothed; position+scale writes only in `'hold'`, snapping byte-exact to `to`/`s1` when settled — never fights the flights), click = `departTo` that stop; unwritten labels don't hit-test (`b.shown` gate; the header is `noHit`). Nav labels skip the buttons' amber throb (steady 0.78 brightness — five labels pulsing in sync read as noise). The list adds ~11 layout units of width, so factory `WELCOME_SIZE` moved 0.80 → 0.90 (three places: slider HTML, the `ud()` default, `CTRL_DEF`) to keep the pre-existing content within ~9% of its old on-screen size; welcome's clearing ellipse stays smaller than the validated case-studies worst case, and the stop's glyph total (~2.4k) is nowhere near the pool. **Commit banner (the horizontal waterfall)**: NOT layout items — `reserveWelcomeBanner` claims ~30 terrain glyphs near the banner line BEFORE the facet partition (marked `owner=100` so pass 2 skips them; pass 3 skips reserved so they're never absorbed), and `updateWelcome`/`updateWelcomeBanner` animate them (v61: as a per-column stencil STREAM — each cell assembles, lingers, and dissolves on its own column clock, so a stat's head is dissolving while its tail arrives; see the v61 paragraph), advancing today → this month → this year → total. Idle banner glyphs sit invisible at home; `releaseWelcome` (called from `disassemble`) restores them fully so the face is intact on departure. **Stats data** comes from `data/stats.json`, written **ahead of time** by a GitHub Actions workflow (`scripts/fetch-stats.js` + `.github/workflows/stats.yml`) — the browser never calls the GitHub API or sees a token. The workflow checks every six hours (05:17, 11:17, 17:17 and 23:17 UTC) and on demand. It ignores `generatedAt` and repository `pushedAt` values during comparison so the bot's own push cannot sustain a cycle of timestamp-only commits. A changed snapshot retains all timestamps. Check with `node --test scripts/fetch-stats.test.js`.

Both profiles call `loadStats()` once per page load. Like the traffic summary, stats come from the public file on `main` with the deployed copy as fallback because bot commits do not rebuild Pages. Local previews read local JSON and can fall back to `data/stats.sample.json`. If the initial response arrives while docked at Welcome, `assembleStop` rebuilds it with the numbers. Everything degrades gracefully when the JSON is missing (placeholder empty calendar, "LOADING COMMITS" banner). All numbers are **public activity only** (the `read:user` token cannot see private repos) and bucketed in **Europe/Copenhagen**. See `README.md` for token rotation / troubleshooting.
