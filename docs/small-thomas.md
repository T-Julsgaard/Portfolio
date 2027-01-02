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
- **A click on him goes home** (`goHome()`). To say so, HOME (`budSign`) is there for the first five seconds he stands on a page,
  once per page load and **wherever the pointer is** (the user's wish; it used to need a hover). H and ME flank his head, which
  serves as the O. He keeps still for it (`budTold()`, the same as while the pointer is on him), so it can be read; a dance he is
  already in runs on. `signUntil` uses `performance.now()` because the animation clock caps long frames. The deadline stays through
  grabs, page changes, Home and Roam; in the air and in somebody's hand the letters are away. The five seconds do not begin
  before he can be seen: not during a flight, not before a fight that has been asked for, and on phones not under the touch guide.
  The cursor, click, tap and drag still work after expiry. Only his face brightens a little. If he
  was lying down he sits up. He does **not** raise an arm (the user asked for that to go). **A drag picks him up**. A button under him always wins.
- **What he does by himself** (`budIdle()`). He picks five activities in random order before repeating the set.
  He visits a heading, goes exploring, dances, plays a trick and rests. His very first choice is active.
  `B.plans` and `B.lastPlan` survive page changes so even short visits show a mix. Keep only the names there.
  The steps in `B.q` refer to the current page's letters and must be cleared on a page or detail change.
  Both twist and disco can happen in silence. Playing music makes disco more likely.
- **Running free** (78% of `budGo` outings): `budRoute()` picks 2–4 stops far from each other, `budDash()` takes him one
  leg on and is asked again on arrival, `budAlong()` puts cartwheels, flips and dives into a long run, `budFly()` takes him off a
  line. A fall ends in a `roll` where there is room for it, the last stretch often in a `slide` to the edge, where he stays
  sitting for 3–6 seconds. Speed carries over between clips: a clip that ends at a run calls `budCarry(v)`, the next one asks
  `budMoving(dir)`. `budSet()` puts a tumbling pose on the ground by its lowest point; `B.curl` rounds his back.
  Otherwise he walks there calmly (`budWay`, `budHop`).
- **Resting** (`budRest`, 5–11 seconds) has three forms: `sit` facing you on the edge, `sit` at the end of a line with his legs over the side, `lie`
  on his back (`budBed` finds the room for it: 4.1 units with nothing above). On small type (`ln.h<1.2`) he never sits
  facing you, his legs would hide the words. `keep:budQuiet` lets a rest go on for as long as somebody types or watches.
- **Places** (`budCan`): the title (`BUD.title`), a wide enough line, picture or logo further down (`budSpot`, where he
  hides little text), and the headings [ ABOUT ME ] and [ PORTFOLIO ] (`BUD.side`, made by `budSides()`, used only
  where they are on the screen: not on upright phones). `budWay(ln,x)` takes him there one leap at a time, over the lines
  in between if that makes the leaps shorter; what is too high he catches by the edge (`budHop`).
- **Long jumps.** `budVisit()` alternates visible headings when leaving the centre. On upright phones he
  runs across the title instead. Both walking and running use `budStep()` to favour smaller climbs and
  `budCross()` for the wide gaps. He takes a run-up from the facing edge, going via the title between columns.
  On 68% of crossings he reaches for the edge, swings and pulls up. The others land on his feet.
  Interrupting the run-up by hovering cancels the queued jump so he cannot launch from the wrong spot.
  After a crossing or long finishing run, `budBow()` has a 40% chance to play the salute from 2.78 s into
  `FIG_FX.flip`. Allow at least 14 seconds between standalone bows.
- **He is not always good at it.** `leap` crosses the gap between two words; a third of the time he is too short, catches the
  edge and pulls himself up. `budHop` sometimes needs two jumps. Some arrivals on a new title are too short as well.
- **He keeps still** (`budQuiet()`) while somebody types, watches a project film or has READ MORE open.
  The three Piano recordings have their own performances, and on Chess he has a seat of his own.
- **Page-specific:** `BUD_HERE` (title pattern → first-visit act, favourite act) with `BUD_STOP` as fallback per page.
  Half of first visits on the title start with that page's act. The rest go straight to his usual mix.
  Special moments: `budWon()` (the chess scene on Chess Review ends) and `budCheer()` (contact form sent).
- On Welcome there is only the big figure. He never returns from the sky there.

## Performing on Interests

What he does on Piano and Chess uses his usual joints, glyphs, HOME hit test and pickup. Reduced motion skips
both. A click still goes HOME.

**Dragged away** he does not go back to his act (the user's wish). Dragged while a recording plays, or on
Chess at any time, he gives up that act until reload (`budStopped`, per recording). Moved while nothing plays, he only
stays off the title until something does (`BUD.away`). `budOff(F)` answers for both, `budRecital(F)` gives the recording key
when he still wants to join in. Another recording calls him back.
Apart from that he is let go as on any page: he falls, lands, sits for 8 to 14 s (`budSitOut`), or until the recording is
over (`budQuiet`), and then lives on. Until 2026-12-30 he was seated for good where he was let go, in mid-air as well, and
looked frozen in space. Never give him a clip that lasts for ever without something that ends it.

- **Piano.** He lands at the middle of the title on entry and waits there in a breathing pose.
  The `approach` flag keeps the jump from restarting, and `ready` keeps idle exploration from taking
  him away. Keep the dance at ordinary brightness. The `lit` flag is for page transitions.
  The two Beethoven recordings select a `BUD_BALLET` sequence by their `ballet` key. The cues give end time in
  seconds, step, landing relative to the title centre, beat count and optional lead side. An array
  in place of the count gives the interior beat times in absolute media seconds. `budBallet`
  samples `currentTime` for both single beats and longer gestures such as the développé. A pause
  holds the pose. Both dances finish upright.
  For `reverie`, he jumps to the last letter of the subtitle (the prose strip between title and
  cover, falling back to the title). `budListen` uses the audio clock to swing his feet and
  recline after ten seconds. With more than 14 of his cells clear of the title he lies back
  with a hand behind his head. Otherwise he props himself up. The last fight owns its own poses.
  At `ended`, he returns to the title first if needed. The return jump carries the recording key
  in `curtain` so switching tracks cancels the salute. `budCurtain` runs on his own clock for three
  claps and a bow to each side, then `budReady`.
- **Chess.** He sits on the S of SOFTWARE PROJECTS and watches. After 30 s (`BUD_PASS`) he takes the short way over
  to ABOUT ME, across the board from piece to piece, sits down at the end of EXPERIENCE, and comes back the same way every 55 to 85 s.
  Until later on 2026-12-30 he hopped on the replay keys for every move; the user did not like it.
  - `budPerches()` lists his seats, the best first. `budPage` sends him to the first. If he already sits in the other column he stays
    on that side. Where the columns are not on the screen the title is his seat, on phones the edge of the board (see "Pictures and chess pieces").
  - `budWatch()`, called first thing in `budIdle`, seats him and starts a crossing (`BUD.trip`). It needs an open board with more than
    11 pieces: in an endgame there is nothing to climb on.
  - `budPass()` is **one stretch of the way**. It is asked again wherever he lands, because the letters and the pieces may have changed. Next comes the
    piece (or, on desktop, a line of the list of games) that is some way ahead and not much higher or lower, with some chance in it. If nothing is
    within reach of his seat he stays and tries again 10 s later. He never goes round over the title.
  - Measured over 300 s at 16:9: 17 crossings of 6.3 to 7.7 s, 3 to 5 pieces each. After 16 s he gives up wherever he is.
  - **The replay waits while he is on his way** (`budPassing()` in `cvTick`), or the ground would leave from under him. The visitor's own
    presses are never held back: a piece that moves takes him along or he leaps after it, as anywhere.

Check Moonlight at 6.2 s, Pathétique at 18.55 s and the original piece at 5 and 17 s, including pause, switching and leaving mid-air.
Pause just before the end, resume and check both bows. On Chess set `BUD.passAt` to the present and let him cross: both ways, with
arrow keys, another game and another page in the middle of it. Drag him on each activity into open space, check
that he lands and moves on, and that Chess and each recording respect their own opt-out.


## How he is built

- **The same characters.** `BUD_R` is the big figure's own picture (`WFIG.scene`, 1,120 characters) plus 355 tiles behind
  it, one per 2×2 cells. All come from `acquireGlyph`, never the portrait's pool: he costs no page any of its glyph
  budget. The tiles hide the text behind him through the depth buffer. They may never reach past his characters, or they show as a
  dark edge round the chest and cover the red line there: tiles at the rim are moved inward when `BUD_R` is made, and since the
  characters of chest and head move together when he turns while a tile keeps its size, `budTrunk`/`budTuck` hold the tiles inside them.
- **Readable when small.** At 4.2 units (the big one: 9.36) his dots are smaller than a pixel and would vanish. `BUD_LOOK`
  makes the characters larger (`size`) and lets the tiles carry the picture's tone (`tone`, `base`), growing with `far` (0 at
  full size, 1 small), so nothing jumps while he shrinks. Larger characters give more light, and he used to look about
  four times as bright as the big figure; `dim` takes that out again. Aim: as dark as the big one, only just light enough
  to be read at this size (average grey of the body on dark: big 24, small about 40). Phones have no edge smoothing and dark ink on a light page reads weaker:
  both have their own values (`BUD_LOOK_INV` for the light palette). Compare side by side on the real page when tuning.
- **Skin on bones.** `BUD_CELLS` stores each character as an offset from its bone; `budSkin()` puts them back for any
  pose. In the rest pose the result is the picture itself, to a third of a pixel. That is what makes the change
  between big and small invisible, so check it after touching joints or proportions (`BUD_J`, `BUD_L`).
- **One unit system on all pages.** X/Y are Welcome layout units: `BUD.U` × tan(angle) seen from the station
  (`budFrame`). He is equally big everywhere; `BUD.c` is 1/22 of his height.
- **Three layers.** (1) `budPose(o)` turns a few numbers into 11 joints (22 floats, order in the comment above
  `budFoot`), with two-bone IK for hands and feet. (2) `BUD_CLIPS` are movements `{s,go(t),end}`; one plays at a time,
  `budPlay(cl,soft,swing)` blends from wherever his joints are (in a straight line, or as angles with `swing`, see "Getting up"), `BUD.q` holds the next steps as functions that are evaluated only
  when their turn comes. (3) `budSkin()` and `budDraw()` hang the characters on the bones. `budLimbs()` keeps every limb
  its own length while one clip blends into the next.
- **Arms.** In `think`, fold from the resting angles and bring the elbows forward. The old hand target
  passed close to the shoulder as the turn crossed the side-view threshold, flipping the elbow through
  the jacket. `budSkin()` now puts the far sleeve behind him gradually at turns of 0.42–0.72, preserving
  the side-sitting silhouette. Reaching gestures use a fixed elbow bend and an outward arc. During a
  pull-up `budBrace()` lets the elbow fold out as his shoulder crosses the planted hand.
- **Ground.** `budLines(F)` turns the page's items into strips with a height profile (`BUD.lines`, top to bottom;
  `BUD.title` is the first wide one). Stencil lines carry `ln` (`layStencilLine`), typeset lines are grouped by size
  and baseline, buttons are flat, pictures and chess pieces have their own outline (see "Pictures and chess pieces"), and the
  other live scenes (`it.demo`) are ground that changes (see "Project scenes"). `budTop(ln,x)` is the ground under
  a foot; `budDip()` lets letters give when he lands. `budTops(ln)` are the
  stretches at full height and `budSeat(ln,d)` puts his hips on one: the top row of an R stops short of the letter's width, so
  `ln.x1` is **not** where he can sit. `budWords(ln)` joins segments into words.
- **The big figure's dances** (`joints:true` in `FIG_FX`: twist, hello, flip, fever) run on his characters directly, cell
  by cell; a second figure made of joints only (`budRig`) tells the clips where his joints are meanwhile. Effects without
  `joints` (pop) cannot be used here. `fx.lead` skips the wait for the disco ball, which exists on Welcome only.
  He plays the twist in full (17.2 s), because the robot is at the end of it; it used to stop after 4.6 s.

## Project scenes

The scenes of Utilr, Cairn, DocuRAG and Entropy Forge are solid too, for him and in the fight, although they change all the time.

- **What is solid** is decided where the scene is written (`DEMOS`). Every row of text carries him, unless it is written while `dMass` is 0:
  what flickers, fills a box or hangs in the air. `dLedge(key,from,to,row,ch,lift)` adds the upper edge of a thing that is more than a row:
  a stone, a waveform, Utilr's screenshot. `ch` is the character whose height counts. A new scene needs a look at both.
- **`budScene`** turns the current picture into lines of kind `'scene'` after each `updateDemo` (every 70 ms). A thing keeps its line
  object from picture to picture (by `key`), so whoever stands on it notices nothing. Gaps of up to four characters are closed.
- **What moves takes him along** (`budCarried`, shared with the chess pieces). A stone (`lift`) that comes down where he stands lifts him
  onto itself. Where the ground is gone, for example when the scene starts again, he jumps to something else; the fighters fall.
- Thomas's ways across the page (`FGT.routes`) are only reckoned again when a line has gone or has changed by more than 1.6 units.
  Doing it every 70 ms would cost too much.
- To check: draw `BUD.lines` over the page at a few times of the scene and compare with what is written there.

## Between big and small

- `snapshotPage(k)` calls `budTake(k)` to keep his characters out of the page flow. It records their positions and
  opacity, plus his sideways movement on Welcome. `budLaunchPose()` starts the crouch where he stands and leaves
  `B.big` at the centre for his return. The first draw uses the captured pose before the jump turns or brightens him.
- During the first 0.26 s, `B.co` blends each character's position offset and starting opacity into the jump.
  Each backing tile takes the average of its own characters (`BUD_R.list[n].members`). Without that link, the
  brightening tiles briefly draw a second silhouette when he leaves mid-step or mid-dance.
- On the way home `flowIn` sets `figure.wait` when `budComing(F)`: the big figure's items (`it.me`) stand in place, invisible,
  until he lands. The final rest clip calls `figRest()` and `budDrop()` in the same frame. Waiting for the next
  `updateFigure()` leaves a frame with nobody there because it runs before `updateBuddy()`. While `figure.wait`
  is on, a click on the figure does nothing. There must never be two of him, and never none.
- `B.lit`: while he changes size he is brighter and nearer than the flying letters, otherwise he drowns in them.
- If he is `gone`, or the 'classic' figure is chosen, there is nothing to hand over and the page simply builds the big one.

## Pictures and chess pieces

- **Pictures** (`budCover`, kind `cover`). The strip follows the photo that is on show, not its ASCII cover: `budRim(key)` reads
  from `COVER_PHOTOS` where each column stops being black (threshold 40). So the ITU letters and Nordic Mining's mark
  with its words are ground, and the black around them is not. Gaps narrower than `BUD_SLIT` are closed. Until the photo is
  decoded the ASCII cover stands in, and `budGround()` swaps the strip in place.
- **Heights differ a lot within one picture.** Use `budHigh(ln,x)`, never `ln.top`, for anything about a `cover`. In the fight a
  rise of more than 1.5 is a wall and a drop of more than 1.2 is a fall.
- **Chess pieces** (`budMen`, `budBoard`, kind `piece`), on the Interests board and in the Chess Review scene. Neighbouring
  pieces on a rank make one strip, with a height per kind of piece (`BUD_MEN`). `budBoard()` runs every frame and does
  nothing until the position changes. Then it changes `BUD.lines` in place: no new array, or everybody's `ln` is stale.
  On Chess Review the names and moves beside the board are ground as well.
- **When a piece moves,** whoever stands on it goes with it (`budCarried`): in a fight he slides along on it (`f.car`), and Thomas
  alone leaps after it (`budShift`). A piece that is taken leaves its square to the one that takes it.
- **Phones** put the Interests board in a fixed place on the screen (`cbMobileLayout`), not where the page has it.
  `mobileChessBox` holds that place and `budMenAt()` turns it into page units, every frame because the view can move. In
  landscape there is no name above the board, upright there is (38 px at scale 1).
  The board covers the title there, so `mobileChessBox.edge` gives him a line of kind `edge` to sit on: over the name beside the clock if
  the music bar leaves 64 px, otherwise the top of the box with the keys, in landscape the end of that box next to the board. With only one
  seat he goes over the pieces and back (`trip.turn`). The line moves in page units while the view sways, so he follows `ln.seat`.
- The replay stands still in a hidden tab. To test riding, override `document.hidden`.

## Picked up and thrown

`budGrab` → mode `held`, `budThrow` → mode `rag`, `budRagEnd` → back to clips. Verlet, fixed 120 steps a second
(`budRagStep`): sticks between the joints, minimum distances against folding, weak kicking while held.

- Lines are **one-way**: solid only from above (compared with the position at the start of the step), so he can be
  dragged up through text. The ragdoll uses the flat `ln.top`, not the profile: letters of different height would let
  limbs fall through. Pictures are the exception: `budHigh(ln,x)` gives their height at that spot. The side columns are added by `budSolids()`: the two headings, and on desktop every link as well (`ln.row`).
  Links move when the lists open and close; `budRide()` moves him along, and he hops off when his link folds away.
- Let go slowly just above a line: he lands on his feet. A picture or chess piece under his feet is asked first (`budThrow`),
  even with his legs still swinging. The text above it is closer than he is tall (3.5 units over the ITU logo), and it
  used to catch his arms, so he could be put on any line but not on the logo. Otherwise he tumbles, lies for a moment and gets up the way he
  fell (see "Getting up"), or pulls himself up if he ended below the edge. He stays where he fell, unless he is in the way there (over text, on a
  link): then he goes somewhere else (`budGo`).
- Off the screen: mode `gone`, 30 s (the user's wish; 5 s was too short, a minute too long) by the real clock (`B.goneT` is a
  `performance.now()` time: his own clock stands still in a hidden tab and lags on a slow page), then `budSky()` drops him onto the title of whatever page is open by then.

### Catches and slips

- Each release gives him an 86% chance to reach after travelling at least 1.25 body heights.
  At impact `budRagStep()` looks for nearby ink under both hands, biased in the direction of the throw.
  He needs room below the ledge. Buttons and moving side links cannot start this catch.
  His momentum carries him into a 2.25 s swing with two efforts before he pulls up.
- If only a leg supports him below a line, `R.hook` records the knee or ankle. He stays in the
  physics simulation, kicks his free leg and reaches up twice. After 1.45 s he slips past just
  that row. The next one can still catch him. Another support under his body can end the struggle
  sooner. Grabbing him clears the hook. Check both ankles with clear space below the row.
- On the edge of a picture he could be snagged, slip and be snagged again for ever (52 s in one test). After 9 s in the
  ragdoll with a line under him, `budRagdoll` ends it.

### Getting up

He used to go from any heap straight into the seated clip, every joint in a straight line in 0.36 s: an upside-down body
shrank through itself and came out upright, as if picked up. The user wants him to get out of it like a person, in the way that fits
how he fell, and it may take longer (typically 4 to 5 s, at most about 8).

`budRagEnd()` looks at the heap and picks one of:

| How he ended | What he does |
|---|---|
| Lying or crumpled on a line (`budRise`, way 0) | over on his stomach, up on his hands (after a hard fall his arms may give way once), hands and knees, one foot forward, a hand on the knee, up |
| Same, with room for his legs in front (way 1) | over on his back, sits up, a hand to his head, rocks forward (does not always make it the first time), feet under him, up |
| No room for either: short words, edges (way 2) | props himself up on the lower arm, pushes, sits facing you, `sit` with `stay`, then `kneel` |
| Folded over a line, head down (`neck<-1.2`) | hands on the edge, heaves himself back onto the line, hands and knees, up |
| Arms over the line, the rest below (`budHook`) | kicks, heaves himself up a little, slips back, then `pull` from `u0=0.22` |
| Hanging by his hands, or wedged | as before (`hang`, `budWedge`), but the blend turns him by angles |

`R.hard` (0..1, the hardest hit of the fall) makes him lie longer, breathe longer and fail more often. Afterwards he mostly shakes himself.

- **Poses are angles** (`budRead`/`budWrite`: hips, spine, head, then angle, bend and lengths of each limb), so his bones keep
  their length and he turns over instead of through himself. `budPlay(…,swing)` blends the same way, and by itself when the clip before was `rising`.
- **`budKeyed(ln,K,o)`** plays key poses. `budGlide` runs a smooth line through them without overshoot. A limb is either angles or a place
  on the letters (`{x,h,s}`), and then it is solved from where the body is at that moment, so a planted hand or foot does not slide.
- **`budHeap()`** is the first key: the heap itself, with everything that touches the ground also known as a place, so that it slides out from there.
- Clip flags: `rising` (getting up: he does not leap for the cursor), `mid` (he is only halfway up, no shortcuts in `budNext`),
  `toe` ([left, right], the foot follows the shin), `soft` (its own blend time).

Traps:

- Plant hands and feet only on `budTops()` stretches, and only where the letters are about as high as where he lies (`ok()`). Otherwise they sink
  between two letters or stand on air. Past the end of a line use `over()`: the foot hangs out over the edge.
- An arm that has far to go crosses **in front of him** (`Z.front`), it does not wheel round the shoulder. When a foot must pass right under low
  hips (he fell in the splits), the knee is drawn up and swung over; solving it as a slide flips the knee in one frame.
- A clip that ends halfway up must be `mid`, and so must the next one. Otherwise a pointer resting on him snaps him upright.

### Getting stuck between rows

Dragging through closely spaced text opens a small gap. A gentle release (under 9 units/s)
or a settled throw can start `budWedge()` if at least two rows overlap him. `budGrip()` checks
the grabbed point first, then his body, so dangling from one hand still works. `budPacked()`
checks for nearby ink on the page's typeset rows. Stencils, controls, captions, covers and
the side navigation stay in place. A single line still catches him normally.

He braces with one hand just ahead of the other, the gap closes partway, then he pushes harder and springs up onto
real letters. Each hop searches nearby ink within 2.2 units sideways and 3.4 units up from the braced
pose. Keep the lowest trapped row within reach. An empty spot at the far end of a paragraph used to
outscore nearby letters. He can get caught twice more on the way out. If still crowded after three hops
he can run to the nearer end. Each shove and hop is an ordinary
clip, so picking him up again or changing pages interrupts it. He can wriggle out while
READ MORE is open, then settles down as usual.

`budPressure()` measures the width of the pose on each row from the eleven joints. Letters
give most near the contact point and sag a little as they move apart. A hard impact also
adds sideways velocity to nearby letters. `budDips()` combines these springs with landing dips.
Only the displayed positions move.
The targets and collision profile stay fixed. A row stays in `BUD.springs` until every letter
has returned exactly to `it.to`. A new page or detail layout discards the old springs.
To check, open a case study's READ MORE and drop him into Methods. Try closing it mid-shove.

## He hangs on to the cursor

Move the cursor about close to him for a while and now and then he crouches, wiggles like a cat and leaps at it. If he gets it he
dangles from it and will not let go (the user's idea: "as if he's just not letting go of the cursor. Until eventually he will").
All of it is in the `CLG`/`clg*` block between his pointer code and the fight.

- **The first time** (`clgMeet`, the user's wish). Until he has had the cursor once after a page load (`CLG.met`) there are no dice and it
  need not move: as soon as it is within `CLG_SEE` (13 units, three times his height) of him he hops, runs after it and jumps on to it. HOME keeps its
  five seconds first. Once he has caught it `met` is true and everything below is as it was: no chase, no pounce.
  - The chase is one step in his queue, `clgGo`, asked again wherever he comes down. **Whatever empties `B.q` ends it** (page change, READ MORE, a fight),
    so there is no flag to reset; `clgAfter()` says whether he is at it. Meanwhile hovering does not stop him and `budPerform` leaves him alone.
  - `clgSpot` picks the nearest place to leap from (`clgReach`), `clgRun` runs there, `budLeg` (shared with `budDash`) takes him to another line. When the
    cursor has moved on the run is planned anew. Past the end of a line he makes a long leap from its edge (`wide`).
  - What is lower than `CLG_LOW` above his feet his hands cannot reach by leaping up. He **pounces** on it, head first and through his own line (`dive` in `clgLeap`).
    Without this he could reach only 7 to 70% of the middle of a page, as he mostly stands on the title. If he misses, `clgFall` finds him a line.
  - A miss only makes him try again. After `CLG_TIRED` (10 s) of running he rests for 5 s; beyond `CLG_FAR`, or where no line is near enough, he looks out for it and gives up for now.
- **Tempted**, every time after that (`clgWatch`): the cursor must keep *moving* near him for 1.2–2.6 s; one that rests there hardly counts. Then the dice:
  `CLG_ODDS`, 35% the first time, more each time after. Afterwards he leaves it alone for 18–34 s. Not while he plays the piano or
  the chess board, while somebody types, during a fight, on touch or with reduced motion.
- **The leap** (`clgLeap`) steers a little; a quick hand can pull the cursor away, and he closes his hands on nothing and drops back.
- **Hanging** (`clgHang`, `clgBody`): mode `held` with `CLG.on`. Since 2027-01-02 this is a body of its own (below), not the ragdoll. A page
  cannot hold the real cursor: it is hidden (`html.bud-cling`) and the one the big figure uses (`#cat-cur`, `welcome-stop.md`) is
  drawn in its place, with his weight on it: it trails, jolts and tips over towards him, but its point stays where the mouse is.
  **Both hands are on it from the catch until he lets go, whatever the mouse does** (the user's wish: one hand coming off for a split second
  looked like a bug). Left in peace he hangs on nearly straight arms, breathes, looks about and pulls himself up to it now and then.
- **Letting go**: tired after 3.6–6 s (`hold` → `want`), he waits until `clgSafe` finds a line he would land on, counting the swing
  he has, then looks down, both hands still on it (`look`), and lets go with both at once. If the ground goes away meanwhile he shakes his head and grabs on again.
  Shaken without end he slips off 2.2 s later, also only above ground. With nothing below him he pulls his knees up and holds on; after
  5 s more he leaps to a line within reach, after 8 s to the nearest one anywhere. He never ends in the void by himself.
  Catching the cursor on the piano page is no opt-out: `budGrab(p,true)` leaves `budStopped` alone.
- **Never a trap.** Links, wheel and page changes work under him and he comes along. A click only jolts him (within 0.45 s of the catch it
  still counts as the click on him it was meant to be). Leaving the window, a hidden tab, the start of a fight, Welcome and Roam give the cursor back at once (`clgEnd`).

**His body** (`CLK`, rewritten 2027-01-02). The ragdoll has no real joints: on the cursor his head lolled up to 150°, his knees bent sideways and
a hand came up to 6.5 units off. Now one part pulls the next along, 240 steps a second (`clgStep`): the shoulders on a springy tether as long as his arms, his
back, each leg, and knees that bend backwards only. `clgHold` starts it with the pose and speed of the leap.
- **Muscles only move the goals** (`clgBody`): the length of the tether (`r0`: chin-ups, holding on tighter when shaken, trembling), `tuck`, `kick`, `cross`.
- **The hands are solved last** (`clgPose`), from the shoulders to the stem. If an arm is too short the shoulders give way, never the hand. An elbow has weight (`K.el`), or it
  flips from side to side.
- **His feet find ground** (`clgFeet`): lowered onto a line he stands on it, and steps along when he is pulled on.
- **His head** is `budFace`: `BUD.fyT` to the side, `BUD.fpT` up, in radians, to be set *every frame* by whoever wants it; otherwise it goes back to 0. It looks at the
  cursor, where he is pulled, at the visitor, or down where he will land. `BUD.back` puts his arms behind his head. Looking up further than about 0.35 opens dark slits under his chin.

**Round and round** (`clgWhirl`, `CLG.wh` 0 to 1, 2027-01-02; the user's wish: as good as holding him by one limb). When the cursor goes in circles he whirls round
it, over the top as well, feet outwards, and the arrow turns with him.
- **Only for circles.** `wn/wd` is how much of the change in the cursor's speed is turning, always the same way (1 in a circle, about 0 to and fro), `wa` how far it has turned
  lately. Both have to be high, at some speed. Random movement and straight shaking stay at 0, and then everything is as it was. Nobody draws an even circle, so once he goes round
  it takes much less to keep him going; before, `wh` sank to 0.5 in the slow part of a circle and he half stood up.
- **One pendulum** (`K.th`, `K.tv`, `CLG_ROUND`: gravity, length, drag). Arms and back are a single stretched line that swings round the *point* of the cursor; `clgStep` draws the shoulders
  and `ph` onto it, only the legs trail behind. The first version, a few hours older, only switched off what keeps him upright: shoulders and back went each their own way, his arms folded to
  half their length and it felt buggy (the user). Not driven by the hands: they turn with the arrow, which turns with him.
- The elbows are turned along with his body (`K.ep`). Without that their lag pulled the forearm up to 2.4 `c` out of length. The hands move together (`clgGap`), or one arm has to bend.
- It ends when he has little swing left and hangs low (`on` in `clgWhirl`), at most 2.5 s after the last circle: about one more turn, upright after 2 to 3 s.
- Angles count on past half a turn (`K.aw`); `clgBody` takes a whole turn off *all* of them at once. An angle added to `CLK` has to go in there too.
- His arms do not tire in a circle, but at most until `CLG_LONG`, and he lets go only once he hangs the right way up again (`calm`).
- **Check it with uneven circles** (speed, radius and middle wander, whole pixels, late events), next to the ragdoll held by a hand on the same path. Perfect ones hid all of the above. 45 to 200 px
  at 0.7 to 2 a second: arms 97% stretched (5% of the frames under 95%; before 88% and 52%), stutter (third difference of the joints) a third of before and well under the ragdoll's.

**Traps.** His arms pull but never push, or he balances upside down *above* the cursor; `clgStep` also swings him down past it. With a hard
spring in place of the tether he looks like a puppet, with less gravity like a balloon. Anything that frees the cursor (`clgFree`) has to send him off as well (`clgOff`), or he stays in `held`.

**Checking** (1440x810, random mouse, circles, shaking, jerks; per frame at 60 fps): a hand at most 0.25 units from the cursor, no frame with one hand, no joint further than
about 7 `c` against the cursor in normal use (9 with jerks). Before the rewrite: one hand off in up to 72% of the frames, joints 18.

## The fight

**TIRED OF ME?**, the last row under ABOUT ME on every page, turns into DOWN FOR A FIGHT? with ✓ YES and ✗ NO under it
(`DARE`, `layDare`, `dareClick`; see `welcome-stop.md`). YES (`fgtCall`) starts the fight, and nothing else does: until
2026-12-30 it was W, A, S or D, which people pressed by accident or never. It begins on the page one is on. From Welcome (he is
too big there) and from the Piano page (that is where it ends) it first opens a page from the list below. `updateBuddy` starts it in the
next frame, wherever he is and even while the page is still changing (`fgtCan`); after 9 s the call lapses. It used to wait for the page and for him to land, 1 to 3 s in which nothing
happened. The new page's letters then fly behind the first picture instead of towards the visitor (`morph.T.deep`, `flowIn`), and he shrinks from his size on Welcome on the way (`fgtFrame`). **He need not be there:** thrown off the page (`gone`, up to 30 s) he drops in from the sky at once,
and from the cursor he lets go. `B.air` stays set while he is gone, so do not wait for it: until 2026-12-30 YES did nothing then. Then a **solid white fighter** drops from the sky onto the title.
The visitor plays the white one and Thomas is the opponent (the user's decision; the first version had it the other way round). All of it is in the
`fgt*`/`FGT*` block after his pointer code; the rest of the page only knows the hooks listed below. In the code `FGT.me` is
the visitor and `FGT.him` is Thomas.

- **The way in** (`FGI`, `fgiStep`; only Esc leaves). `wait` lasts a frame or two, then
  `him`: the camera rushes up to Thomas while the page is slashed away behind him, red lines shoot past, the red outline climbs up him,
  thicker than later, and THOMAS slams in. No key or click skips it (the user's wish, 2026-12-30; before, any of them led on). `me`, once the page holds and he stands on a line: a cut, and the white one crashes down, YOU,
  and there it waits for the keys (below). `out`: back to the page, FIGHT!, the
  HUD comes, and for 5 s a small YOU with an arrow hangs over the white one (`fgiTag`). Thomas waits 1.5 s before he moves (`FGT.from`).
  - **The keys** (`FGI.keys`, `fgiKeys`, `fgiKeysDraw`). 0.62 s after YOU the camera goes back a little, YOU moves up, and W A S D N M slam in
    one after the other, drawn in characters, each with what it is for. Every one has to be pressed once (Space counts as W); nothing else
    leads on, neither a click nor the arrows. A press stamps the key full, with the letter left out as on the page's buttons, and the
    white one does it on the spot (`fgiHands`): he runs, jumps, goes down, hits and kicks, stays on the title and comes back to his place.
    `fgiPress` keeps the score, 0.66 s after the last one it goes on. 30 s without a key and Thomas leaves, as in the fight.
    The jump is lower than in the fight and the camera goes up with it, so his head stays in the picture. In the light palette the
    waiting keys need far more ink to look the same (`tone`). The window may change size meanwhile: `fgiDraw` follows it.
  - The camera does not move. `fgiLens` cuts a piece out of the page's own view (`camera.setViewOffset`), `fgiCamera` only tips it over.
    A camera that really moves sideways pulls the figures apart: their characters, tiles and outline lie at different depths.
  - The lines are one plane over the whole window right behind the figures (`fgiMesh`, `renderOrder` -4, writes depth). Its shader
    fills a grid with characters from a small canvas (`fgiAtlas`) and keeps it dark round the figure and behind the word.
    The outline is drawn without depth meanwhile, as in the last fight. The shader is compiled while the question is open (`fgiWarm`) and `FGI.mat` is kept,
    or the first picture would hang for a moment.
  - Neither of them can do anything until it is over. The CSS class `fight-intro` hides the HUD, music, links, chess board and form.
  - `fgiEnd` clears everything and is called by `fgtDrop`, on a page change and at the end. A page change in the middle of it drops
    the white one in on the new page.
- **Keys** (`fgtKey`, capture phase, by `e.code`): A/D run, W or Space jump (again in the air: second jump), S drop through a
  line, N hit, M kick, Esc stop. N N N is jab, cross, uppercut; running + M a slide; W + M a flying kick; S + M in the air a
  stomp that bounces. All of them only belong to the fight while it is on. Nothing happens in a text field, with
  Ctrl/Alt/Cmd, on phones (no keyboard) or with reduced motion.
- **Rules** (`fgtStep`, 120 steps a second, `FGT_ATK` for the moves). Both obey the same `fgtMove` with the same speed and
  weight, and at level 1 the same strength (`FGT_PUSH`). Only a tie, both blows landing in the same step, goes to Thomas (`fgtHits(him)` comes first). Every blow adds to a percentage, and the percentage makes the next one push further
  (`fgtStrike`: `1+hurt*0.024`). A point is scored by getting the other one **off the screen**. Lines are
  ground from above only, as for the thrown Thomas; hands catch the end of a line when there is nothing below (`fgtReach`).
- **Thomas's health** (`FGT.hp`, per cent, `fgtHp`). Only he has it; the visitor has the percentage (`hurt`), which is not shown. A point of damage costs
  him `FGT_HP_HIT`, leaving the page `FGT_HP_OUT`. At `FGT_LAST` (30), and not before they have fought on `FGT_ROUND` (4) pages, the last fight
  begins (if he is low earlier, the pages change every 5 s until then), see `final-fight.md`. He keeps `FGT_FLOOR` for it. If that cannot
  start (the piece did not load) the bar runs out on the page: `FGT.over`, the blow throws him, and `fgtOver` ends the fight.
  In the HUD the bar is a row of 16 `#`: white is left, red has just been lost.
- **The HUD** (`#fight-hud`, `fgtHud`) shows the score and his health, nothing else (2026-12-30, the user's wish). The visitor's percentage and the line with the keys are gone:
  the percentage only decides how far a blow throws, and everybody has pressed every key on the way in. So the combinations (N N N, slide, flying kick, stomp) are
  explained nowhere on the site. `.fh-note` (`fgtHudNext`) under the row is for two short lines in the last fight and takes no room. It also
  counted down to the next page and named it; that was filler (the user), so the page simply changes.
  The bar only goes down, so everybody gets to the last fight: on the 4th to 6th page, a beginner on the 7th or 8th (1.5 to 2.5 minutes).
- **The red line round him** (`FGT_RIM`, `fgtRimStep`, `fgtRim`). He is dark on black and was hard to follow. When a fight starts a red
  outline climbs from his feet to his head (`on` 1.1 s), and when it ends it goes back down (`off`). A light keeps running round it, faster
  the less health he has, and the line grows from `px` 1.6 to about 2 screen pixels. It turns white (black on the white page) when he is hit.
  - Behind each of his 1,120 characters lie two flat boxes, a red one and, just in front, one in the colour of the page that is the
    line's width smaller. Only the silhouette shows, in any pose. One `InstancedMesh` of its own, so it takes nothing from the glyph pool;
    it exists only while the line does. `budDraw` draws it, so whoever is not drawn has no line.
  - Not `GLYPH_MAT`: that turns a shape towards the camera before the instance matrix scales it, which bends boxes that are not square.
  - In the last fight it takes its scale and place from `FV`, like the figures. A black sheet lies close behind them there and writes depth,
    so in there the boxes go without depth and are drawn after the sheet and the notes (`renderOrder` -1).
  - About 0.13 ms a frame.
- **How good he is adapts to the visitor** (`FGT.lvl`, 0 to 1; `fgtLearn`, `fgtAim`, `fgtTune`). At full strength, as he was until
  2026-12-30, he landed 8 blows for 2 of a good player: "way too hard and not a pleasant experience" (the user). What they want: at first
  about 3:1 to him, then easier step by step until the visitor lands 2 or 3 for each of his, so that it feels like getting better.
  - Every blow moves `lvl` by `FGT_STEP`: the visitor's up by (1 - share), his own down by share, up to 2.4 times as far in a run of
    unanswered ones. With unequal steps like these it settles where the visitor lands exactly that share of the blows, whoever they are.
    A K.O. of the visitor counts as one more blow against them, also when they fell off by themselves.
  - `FGT_AIM` is that share on the 1st, 2nd ... page, `FGT_AIM_LAST` at the start and the end of the last fight, which begins with a second wind
    (`FGT_WIND`). **To make the whole fight harder or easier, change these numbers**, not his mind: the level makes up for anything else.
  - `fgtTune` mixes `FGT_MIND` (level 1) with `FGT_EASY` (level 0) before every look: how late he sees, how many ideas he weighs, how much he minds
    being hit, and `hold`, how long he waits after a blow before the next. He moves, dodges and jumps on meanwhile. At any level he stands still
    at most 14 % of the time, 2.5 s at the longest. `FGT_PUSH`: at low levels his blows push less and the visitor's more. That is the one place where the two are not equal.
  - The level stays for the next fight, which begins 0.2 above it.
- **Thomas's head** (`fgtThink`), at his best. He does it by thinking ahead, not by cheating:
  - Close to the visitor (`fgtPlan`) he looks, weighs some two dozen ideas (`fgtIdeas`: a few keys at certain moments) and acts on the
    best one `FGT_MIND.see` = 0.06 s after he looked, over and over. The work is spread over the steps in between.
  - Each idea is played 0.62 s ahead (`fgtPlay`) with two ghosts **by the real rules**, against four things the visitor may do
    (`fgtGuess`): go on, hit, kick, jump, or back off, weighted by what they have done lately (`fgtWatch`). `fgtWorth` judges the
    end: damage both ways, who is off the page (`fgtFate` plays on until they land or not), position, distance.
  - Before he acts he checks the idea once more with nobody there. Kicks and stomps that only end well if they hit would take him
    over the edge otherwise. If no idea brings him back (`ai.lost`), the careful landing code takes over.
  - He sees bodies and blows that have begun, never the keys (`foe.in`, `foe.want`). That and his reaction time are the way to beat him.
  - Further off he takes the quickest chain of jumps (`fgtRoutes`, `fgtRoute`, `fgtSim`), and after 4 s far apart one big leap.
  - He stops attacking after 9 s without a key, and the fight ends after 30 s.
- **`FGT.dry`** is true while he plays something through. Everything in the rules that can be seen, heard or counted must do nothing
  then: sparks, sounds, dips, hit-stop, score, clips. A new effect inside `fgtMove`, `fgtHits`, `fgtStrike`, `fgtLand` or `fgtOut` needs that check.
  The order of moves and hits in `fgtPlay` must match `fgtStep`: when they differed he lost half his exchanges believing he would win them.
- **Measured** in fast forward with six kinds of player: four scripted ones, who see him 0.27 to 0.5 s late and press keys more or less well, and his own
  head 0.35 and 0.24 s late. Share of the blows the visitor lands, page by page, 4 to 7 fights each:

  | Page | 1 | 2 | 3 | 4 | 5 | 6 |
  |---|---|---|---|---|---|---|
  | asked for (`FGT_AIM`) | 25 % | 42 % | 58 % | 68 % | 72 % | 72 % |
  | beginner | 21 % | 45 % | 62 % | 65 % | 67 % | 61 % |
  | casual | 29 % | 46 % | 54 % | 65 % | 73 % | 71 % |
  | mashing keys | 31 % | 51 % | 64 % | 60 % | 76 % | 68 % |
  | good | 30 % | 45 % | 54 % | 70 % | 69 % | 73 % |
  | strong | 39 % | 43 % | 64 % | 54 % | 65 % | 69 % |
  | very strong | 29 % | 55 % | 50 % | 61 % | 69 % | 74 % |

  At a fixed level 0 even the beginner lands about 75 %, at 1 a good one 20 %. New values in `FGT_EASY` have to keep the lower end well above `FGT_AIM`,
  or beginners never get there. Of `FGT_MIND`, `see` matters most (0.12 is hardly easier); more `ideas` cost time and gain little.
  These are scripts, not people. A fight costs 0.4 ms per frame, 2 ms at most now and then.
- **Two bodies, one skeleton.** Thomas is `BUD` itself. `fgtBe(f,fn)` lends the white one's fields (`FGT_BODY`) to `BUD` while
  `fn` runs, so `budPose`, `budSkin` and `budDraw` serve both.
- **Looks.** Thomas looks exactly as he does the rest of the time (the user's wish): no `BUD.lit`, no brighter tiles, not moved
  forward. The white one is one flat tone, characters and tiles alike, and is drawn 0.55 nearer. In the light palette he is ink.
  Nothing dark may show inside him, it looks like an outline: his tiles are larger (`FGT_TILE`), `seam` closes the slit between a
  hanging sleeve and the chest, and characters that are half faded at the rim are left out (they drew a dotted line).
- **A hit** (`FGT_FLASH`, 0.22 s). The white one turns red and his pieces are knocked loose (`FGT_LOOSE`), then snap back. He must
  not get darker or show shading, or he looks like Thomas for a moment. Thomas's own characters take on some red, no more.
- **The arena changes by itself** (`fgtTravel`) every 15–24 s (`FGT_STAY`), in rounds through `FGT_ARENAS`: any
  Experience entry, ITU, Chess (Interests), AI in radiology, Secret sharing, Erdős problem 45, Chess Review, Contact (the user's list; never
  Download CV). Plain shuffling felt "always the same": Piano was among the first three in 43 % of the fights and the two research pages
  followed each other in 29 %. So `fgtDeal` picks the best of up to 80 shuffles: nothing that was among the last three (`FGT.past`, kept from one
  fight to the next) and never two entries of the same page in a row, if possible not with one page between them either. **Never Piano**: that page is kept for the last fight (the user's wish, twice).
  The two chess pages count as one page for this (`fgtKind`), so they do not follow each other. The last fight waits until they have been on 4 pages (`FGT.seen`).
  Contact has no entries, hence no `scrollOrder`. Entries are named by their cover, so reordering a gallery does no harm. Nothing announces the change. Travel pauses during a READ MORE or READ LESS transition (`F.moreSwap`), while a film plays, in the auto tour and after 6 s without a key. Once the detail text settles, the timer runs as on the cover. Both fighters must be back from a knockout and done leaping between pages before the next change.
- **Page changes** take the fight along (`fgtPage`: both leap and land with the new text; `finGo` on the way to the last fight); READ MORE too. Welcome, Roam and
  `budDrop` end it (`fgtStop`, `fgtDrop`).
- **The camera looks up after him** (`FGT_LOOK`, `fgtLook`, added to the pitch in `frame()`), but only when the visitor's fighter would leave the picture at the top:
  the user's wish. The first version kept room for a jump over whatever line he stood on, and in a wide window it was tipped all the time.
  - It stays where it is and only tips, like the visitor's own drag, just far enough to keep his head in the picture. The two together never go past the drag's limit
    (`DOCK_LOOK_PITCH`, 12°).
  - While he rises it looks ahead by `lead` seconds, never higher than he will get, or it would be late. Up at once, down slowly. Thomas alone up there does not move it,
    nor does a page change (`arc`) or the drop from the sky.
  - How much that is depends on the window: **the wider it is, the lower its upper edge** (`BUD.vt`: 20.6 at 16:9, 18 at 1920 x 945, 15.7 at 2560 x 1080). Check a change here in all three.
    On the MSc page no jump tips it in any of them, a kick straight up (30) by 0, 2 and 4.4°. From the Chess title, the highest, a jump is 0.6° at 16:9 and 2.2° at 1920 x 945, a double jump
    4.2 and 6.5°, that kick 7.4 and 9.8°.
  - Not in the way in, and not in the last fight: there the picture fills the window and there is nothing above it.
- **On the Chess board** the pieces move under them and carry them along (`budCarried`). `budMask` cuts the white one out of the board 3 px wider all round:
  that dark line is what keeps him apart from the light squares.
- **Effects:** sparks are glyphs from the page's pool (`FGT.fx`), text near a blow is pushed aside (`fgtShock`), K.O. is built from
  button tiles. Sounds (`fgtSnd`) are made on the spot and follow the music bar's mute button. Score and health: `#fight-hud`.
- **Hooks:** `budPage`, `updateBuddy` (before `budPerform`), `budDrop`, `budLeave`, `budDraw`, `budComing`, `budMask`.

**Traps.** A jump must be reckoned exactly as it is made (`fgtLeap` is shared for that), or he believes he cannot reach what he
can. After dropping through a line `noHang` keeps his hands off it, or he climbs straight back. Where an opponent will land
is only trusted in the last 0.75 s of the jump. The line he is after is kept for 4 s (`ai.goal`); without that he turns round at every
hop. New layouts: every line should be reachable from every other (`fgtRoute` between all pairs of `FGT.solid`).

## Modes

`off` (Welcome, Roam: no characters allocated) · `on` · `held` (by the visitor, or by himself from the cursor: `CLG.on`) · `rag` · `gone` · `home` (growing back) · `leave`
(Roam: his characters fly into the portrait) · `fight` (`fgtFrame` moves and draws him, no clips). Every page change goes through `budPage(F)` whatever the mode.
The columns outlive the page. If he stands or sits in one he stays there. Otherwise `budNew` favours the new
title or a nearby foothold when the page changes mid-climb or mid-flight. He always leaves Welcome for the title.

## Invariants and traps

- `BUD.ln===null` or `BUD.air` means no ground under him. Clips that assume ground must not start then: the hover and
  quiet shortcuts in `budNext()` check both, otherwise he teleports up from a line he is hanging from.
- He has his own clock and `dt` (cap 0.12 s): `frame()` caps lower, and he would land after the text.
- `BUD.lines` and `BUD.side` are rebuilt (new page, resize), `BUD.ln` must then point at a new strip: `budSides()` does that
  for the columns.
- The pointer can rest while he moves away (page change by keyboard): `updateBuddy` drops `B.hover` when it is no longer on him.
- Changes that move the text without turning the page (READ MORE) need `budRelay(F)`.
- Reduced motion: he stands still near the end of the title, a click goes home, he cannot be dragged.
- Light palette: he is drawn in ink like the big figure (`setImgColor`), without a flip of his shading.
- The tiles behind H and ME must stop at the gap around his head, otherwise they cover half his face.
- On Contact, `cfShowThomas()` uses the visible tiles from `BUD_R.own` onward and the HOME sign's
  backing tiles to mask the HTML form. Keep this after `updateBuddy()` so the silhouette follows
  the current pose, including when he is held or thrown.
- He cannot reach the ground with his hands (short arms, as in the picture): no push-ups, no knocking by hand.
- Phones: bigger touch area, 14 px before a press becomes a drag, no links to land on (sideways the two column headings are
  places for him, upright they are off the screen), and while he only stands, sits or lies he is redrawn ~20 times a second (`calm` clips). A swipe that starts on him lifts him and does not turn the page.

## Checking changes

Feel and frame rate can only be judged in a real browser. For everything else, step the clock instead of
watching: freeze `performance.now`/`requestAnimationFrame`, advance in 17–50 ms steps and look at `BUD.mode`, `BUD.ln`
and the joints `BUD.J` (no NaN, never `on` without ground, never off screen). Test every entry in the list: a new title
is new ground. On the project pages let a whole scene run, start again included. In the way in: every key, Esc, no key at all, a page change and a new window size while it waits.
Try page change, HOME and ROAM while he sits, lies, is in a column, held, falling, fighting and gone, HOME cut short by another page, and
leaving Welcome in the middle of a dance. Look at the change of size as a strip of frames in both palettes.
For the first chase: set `CLG.met=false` and `BUD.signUntil` to the past, put the cursor (`CLG.x/y/over`) at random places within 13 units on every
page. A cursor at rest should be caught at the first leap wherever a line is near, and no joint should move more than about 1.1 units in 1/60 s.
For getting up: throw him a few hundred times at random (`budGrab`, a random pull, `budThrow`) on several pages and measure the largest joint
movement per 1/60 s from `budRagEnd` until he stands. It should stay under about 3 c (6 and more was a flipped knee or arm), with no throw that never
ends. Draw the worst ones as a strip of frames. Also grab him, turn the page and press HOME halfway up, and leave the pointer resting on him.
