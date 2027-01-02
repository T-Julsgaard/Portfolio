# The last fight

Built 2026-12-30, and redone the same day: the first version had wide made-up blocks to stand on and a second plane in the sky, and Thomas
wanted neither. **What one stands on are the notes of the piece, every one of them, and it happens in the picture on the Piano page.**
Desktop only, like the fight it ends (`small-thomas.md`, "The fight"). Code: the block `THE LAST FIGHT` in `index.html`, everything called
`FIN*` / `fin*`. The piece itself, its notes and the falling notes on the page: `facets.md`, "Thomas's own piece on Piano".

## What happens

1. Thomas's health (`FGT.hp`) falls to `FGT_LAST`. They must have fought on at least 4 pages before (`FGT_ROUND`). `finCall`, asked every frame by `fgtTravel`, waits until both stand somewhere inside the window
   (on the title counts, however high it is; after 3 s it is enough that both can be seen, after 6 s that nobody is out) and opens Interests > Piano. Both leap along with the letters and land on the line above the picture, one on each side
   (`FIN.st` = `page`). The still turns into notes under them, and the recording starts, from the very beginning of the piece.
2. After `FIN_WAY.look` seconds `finRise`: they jump off that line and dive into the picture, and the camera goes in with them (`rise`, `FIN_RISE` seconds) until the
   keyboard runs from one side of the window to the other. All of this is one shot (below, "The way in"). LAST FIGHT comes together in Thomas's red (`fgtWord` takes a colour): in white it was lost among the notes.
3. `on`: they fight on the notes. Whoever is squashed comes back from above, as often as it takes: Thomas wants to hear his piece to the end
   (the visitor had three lives until 2026-12-30). A visitor who is squashed gives him a point, he himself also loses health.
4. `end`, in one of two ways. His health is gone: K.O., the music dies away and the notes stop. Or the piece is over (`finSong`, at its last
   note, `plan.end`), and the last chord rings out in full (`FIN.song`). Either way the score decides between YOU WIN, THOMAS WINS and DRAW (`fgtVerdict`).
   The score is the one of the whole fight, from the pages on.
5. `show`: who won, with both of them in the picture (below, "The verdict").
6. `back`: out to the page, where he claps and bows, or cheers.

Esc, another page and Roam all end it early. Doing nothing does not, unlike on the pages: one may just listen. Esc takes the way `back`; a page change and Roam put everything away
at once (`finKill`). A page change has to end the whole fight with it (`finLeave`): his health is still low, so `finCall` would take the visitor
straight back to Piano. It did until 2026-12-30. The same goes for leaving Piano before the camera zooms in; whoever turns to another page before Piano is
there is let go after 8 s. In the picture keys, wheel and buttons cannot turn the page, only the browser can. If the recording or the notes are not loaded, `finReady` is false and the health bar simply runs out on the page.
Loading starts when his health is under 85 (`finPrep`).

READ MORE can stay open through the last hit on a page. Both `fgtTravel` and `finCall` wait for the text to finish moving (`F.moreSwap`).
Waiting for `F.moreDetail` to clear used to strand fights on pages such as Orange Wheel Advisory, with Thomas stuck at the 24% reserved for Piano.

The fight needs the falling notes. The Piano page may show the sheet music, so `finCall` and `finTick` ask `facetGoVideo` for the view `'notes'`, and the paper
is never open while `FIN.on` (`updateSheet`). The visitor's own choice (`SHEET.view`) stays as it was.

## The way in

One shot since 2026-12-30: from the call until they stand on the notes both can be seen all the time, and the camera travels with them. Before, the user saw them "jump out of the scene and
then back into the new piano scene", and so it was: `fgtArc` puts its highest point above the place it aims at, and the notes they aimed at were still far above the window. They were
400 to 1300 pixels over the upper edge for 2 to 4 seconds, while the camera zoomed in on an empty picture.

- **A ride** (`FIN.ride`, `finGo`, `finFly`): both are in the state `arc` (no keys, blows or walls), but where they are is reckoned in **page units**, as if only they moved, and turned into the
  fighters' own units of that moment (`FV`) at the end. So the change of scale does not show in their path. Do not use `fgtArc` for this.
- **First leap**, onto the text line above the picture (`finGo`, called by `budPage` in place of `fgtPage`, or by `finTick` if they are on Piano already). `finCall` sends the new page's letters
  straight into the still of Thomas's own piece (`facetGoVideo`); otherwise the still of the first video would appear and be swapped. If another still is showing, they wait `FIN_WAY.swap`.
- **Second leap** (`finRise`): up by `FIN_WAY.lift`, a somersault, and down past the title. The note they land on is chosen by where it will be at the end (`finNote`, `finAt`), above the middle,
  because LAST FIGHT stands there. There they stand still for 0.7 s (`FGT.from`). They used to blink for 0.8 s instead (`inv`), which looked like a fault.
- **The camera** (`finFollow`, result in `FIN.eye`): on the page it comes a little closer and turns to them. In the second leap their place *in the window* goes evenly from where it is to where it
  will be, and the camera follows from that. Whatever happens, it is held so that both fit in.
- **Two ways of turning.** On the page it only shifts its lens (`finLens`, `camera.setViewOffset`, as `fgiLens`), and goes over into really moving while p goes to 0.4 (`FIN.eye.l`). The mesh lies a
  little nearer than the picture it covers, and a camera that has moved sees the two shifted: the notes jumped by some pixels when the mesh appeared.
- `finStraight` is the plain view from p. On the way back, and when somebody leaves on the way in, it starts from where the camera is (`E.dev`). If the fight is dropped, the camera goes home
  in 0.6 s (`E.on`, in `finZoom`).

Measured at 60 frames a second, from the call to the notes, 1600x900, 1280x900 and 2560x1080, from other pages and from Piano itself, also with one of them hanging, hit, in the air, knocked out or in a side column:

| | Before | Now |
|---|---|---|
| Length | 4.6 to 5.5 s | 3.3 to 3.9 s |
| Frames with one of them not wholly in the window | 110 to 264 | 0 |
| Smallest distance to the edge | -413 to -1286 px | 0 to 143 px |

The small distances are at the top, in the first leap from a page whose title is high up (Software, Research, Case Studies). `finCall` must count standing on such a title as
inside the window: for an hour it did not, and in a 2560x1080 window the last fight never began there. To measure this without drawing, call `camera.updateMatrixWorld()` first, or the camera is an old one. `FIN_WAY` holds all the numbers.

## One world

The picture never moves. The mesh of the last fight is laid exactly over the page's (`finPlace`, from `F.vPlane`), and at `FIN.p` = 0
it looks like it: same colours, same keyboard height, same 3.4 seconds of music (`FIN_SHOW`, `rollDraw`). While the camera zooms in (`finZoom`,
through the tangent of half the angle, not by dividing the angle; `finCamera` moves it) the picture opens upwards,
the keys get lower and 6 seconds fit in. A sheet in the background colour (`finMesh`) grows with it and writes depth, so the page's letters disappear behind it.

`rollDraw` fills one instanced mesh (`rollMesh`) for either view. On the way in the page already uses `FIN.tau` and the
dimensions at p = 0. In the fight `finDraw` uses the real ledges. The bright lip runs from `l.x0` to `l.x1` at `l.top`.
Count the rows of letters from there even when the top is out of sight or the foot has sunk into the keys. From
p = 0 to 0.4 the page grids give way to finer ones (`uFine`, five letters across a white note, four a black one).
Take the pixel size before wrapping to the next letter, or the rows shimmer. The key and start time seed the
gaps in a long note's tail. Each letter can change by one step on the portrait's ramp without moving the gaps.
Short notes stay dense. Red Xs flash on `l.hit`, `press` overrides played keys and `floor` lights the line above them.
The three sparks share one extra quad per struck key, with no ledge of their own.

- **Arena units**: the fighters' own, 4.2 to a head. The view is `FIN_WIDE`*2 wide, or more if that would make it lower than `FIN_HALF`*2.
  On the page it is about 73 wide, so they come a little closer. `BUD.vt/vw` hold the arena's size until `finReturn` puts the page's back.
- `FIN.k` is one arena unit in page units, `FIN.cx cy` the middle of the arena on the page.
- **`FV`** is how figures and sparks get onto the page: their scale and where their middle is. It is 1, 0, 0 except here, and goes to
  the arena's as p goes to 1, so both seem to keep their size while they shrink into the picture. Whatever draws a fighter or a spark has to use it
  (`budDraw`, `fgtShow`, `fgtFx`).

## Time

`FIN.tau` is seconds since the first note of Reverie. Thomas wants the whole piece, from the start: it builds up as he wrote it, and a short
fight may be over before Agitato, 48 s in (until 2026-12-30 the last fight began there). It runs by itself and is drawn towards the sound file (`finSound`); without sound it just runs. Where
a note is follows from it. The piece is played once: its last note comes after 106 s, and the recording goes on for 5 s more, about as long as the verdict and
the way back take.
**How loud** (`FIN_VOL`, `finSound`): the music bar's slider counts here too, but bent: the element gets `level^FIN_VOL.k` (0.55). At the default level of 0.03 that is
0.145, at 0.15 it is 0.35, at 0.45 it is 0.65, so the piece gains most where the slider is low. Slider at zero or mute is silence. It took three goes: at first the recording
ignored the slider and played at 1.0; then it got the level times 1.4, 0.042 at the default, and that was "way too quiet" (the user). The file is as loud as
any song on YouTube (-13.5 LUFS), but the songs are only background, and here blows and falls play over it. So all the fight's sounds are
turned down to `FIN_VOL.fx` (0.55) in the last fight (`fgtSnd`). To make the piece louder, lower `k`.
Since 2026-12-31 the default level is 0.15, and the piece is never softer than on the Piano page (level times `PIANO_GAIN.own`, which is the larger of the two from about 0.14 up).
`finSound` sets it every frame until `finKill`, which gives the element back to `followSlider`. Before that, the recording on the Piano page stayed silent after a K.O.
The file is fetched whole and played from a blob: `python -m http.server` cannot send a file from the middle, and seeking would silently
go back to 0.

## The notes

- **Every note is a line** (`finPlan`, `finKey`, `finTops`): `budFlat` of kind `note`, as wide as its key, as tall as it is long (at least 0.55),
  and its lower edge reaches the keys when it sounds. Nothing is widened, merged, moved or left out. About 100 are on
  screen. Solid from above only: up through them with a jump, down with S.
- `finTops` moves them once per frame and carries whoever stands on one.
- **Nobody catches hold of a note** (`fgtReach` is not asked in here). For a few hours on 2026-12-30 a near miss was caught and pulled up; the user had it taken out
  again: there are notes everywhere, so it got in the way.
- The camera does not look up after them as it does on the pages (`fgtLook`): the picture fills the window, and the notes come down to them anyway.
- **Red ones**: 24 in the piece, the first after 11 s. Of the loudest (`FIN_LOUD`) those at least 0.9 s apart; they nearly all come from Agitato on,
  so in the quiet parts the loudest note around is red too, `FIN_APART` seconds from any other. In their own place and at the same speed as the rest. Not to stand on, and
  touching one throws a fighter down (or up, if he came from above).
- **The keys** squash (`finSquash`, `finBurst`): a point for the other one, and `FIN_HP_OUT` if it was Thomas. The sides are walls (`finEdge`).
- **The upper edge is a ceiling** (`finTop`, `finRoof`, 2026-12-30; the user's wish: nobody gets out of the picture, and it is harder that way). Heads stop `FIN_ROOF` under
  the edge. A jump simply ends there; whoever is knocked against it hard comes back down with a bump. Before, the visitor's stand-in had
  his head out of sight 12 to 27 % of the time at 16:9, and both could be out of it completely. Only going up is stopped: `finSpawn` still drops them in from above. The same rule for
  both, and Thomas reckons with it: in `fgtSim` and in `finGhost`. For the ghosts it rises with the
  keys, as their notes stand still. It follows `BUD.vt`, so it fits every window (feet at most 13.65 at 16:9, 11.65 at 2560 x 1080).
- **The last bars**: in the last `FIN_SAFE` seconds there is hardly a note left to land on, so the keys become a line like any other (`FIN.floor`), and the
  line above them glows. Otherwise both would be squashed at the end of every song, whatever they did.

## The verdict

Until 2026-12-30 only the words YOU WIN flew together, and it was not clear who had won. Now (`finStage`, `finPods`, `FIN_POD`, state `show`, 8.6 s):

- The notes that are left crumble. Two chords of four white keys come up out of the keyboard, the visitor's keys held down in white and Thomas's in red (`rollDraw`), and
  both leap onto them; whoever was out drops in from above. The camera goes `FIN_POD.push` closer (`Z.push`, used by `finZoom` and `finCamera`).
- Their scores stand over their heads, in the stencil tiles of the way in (`finSign`, `finSpell`, `finSigns`), and count up: the visitor's in white, Thomas's in red.
  Until 2026-12-31 YOU and THOMAS stood above the scores as well. In windows wider than about 16:9 the winner's name rose into the verdict, and the verdict names him anyway.
  The view is lowest from 2:1 on (`FIN_HALF`); there about 0.4 units are left between the winner's score and the verdict, so nothing more fits above it.
- Then the verdict slams in. The winner's chord rises, he cheers and somersaults, and characters spray up beside him; the other chord sinks, its score goes dim, and he hangs
  his head (`finSad`). In a draw both scratch their heads.
- **A K.O. ends the fight but does not win it** (2026-12-31, the user's wish). Until then an empty health bar won whatever the score, and YOU WIN BY K.O. under 4 : 9
  looked like a mistake. `fgtHp` sets `FGT.over` with `ko` and `win`, which only means that he lies there beaten; `finStage` asks `fgtVerdict` once the points are final. If the last
  blow sends him onto the keys, that point still counts. A visitor who falls after the end gives him none (`finSquash`).
- The two chords are ordinary notes in `Z.live` (`pod`), but each fighter stands on one line over the four (`P.ln`). `finPods` takes the place of `finTops` until they are back on the
  page. Nobody can do anything meanwhile (`finStill`), and only Esc leads out early. The letters are pool glyphs; `finKill` gives them back.

## His head

The same as on the pages (`fgtPlan`, see `small-thomas.md`): he plays his ideas through with two ghosts by the real rules. Three things
are different in here.

- **The ghosts know the notes.** `finFrozen` copies those within reach as they are when he looks, the red ones too (`L.sky.hot`), because the
  real ones move on while he thinks. All notes fall at one speed, so for the ghosts they stand still, the keys come up instead, and whoever is
  in the air falls `FIN.v` slower (`finGhost`, `fgtSim`). Walls, ceiling, keys and red notes hit them as they hit the fighters (`finBurns`, `finBurn`).
  **A new rule in `finTops`, `finEdge` or `finHot` has to go into `finGhost` too**, or he misjudges it. Nothing that can be seen, heard or
  counted may happen while `FGT.dry` is set.
- **Climbing.** `finWays` lists every jump from where he is, the best first: how long that note will last, then how near it is to the
  visitor. The best few go into the fight as ideas of their own. `finWorth` adds time left, height, the visitor's trouble, and who is in the
  air with nothing below (`FIN_MIND`). Before `fgtSim` is asked in here, `finLook` has to pick the notes a jump can reach (`FIN.near`): there are about 100.
- Once the keys are ground (`FIN.floor`) `finSky()` is false, and he thinks as on the pages: nothing comes up from below any more.
- With nobody near, or no idea that gets him home, `finThink` does only the climbing and keeps away from the red notes.

Bitten once: a `//` comment in the middle of a line of `fgtSim` swallowed the code behind it, the second jump. It is still valid
JavaScript, so the syntax check says nothing. The symptom was that Thomas never planned a double jump, on the pages either. Comments go at the end of a line.

## Checked how

How good he is adapts to the visitor in here as well (`FGT.lvl`, see `small-thomas.md`). He begins with a second wind (`FGT_WIND`), and
`FGT_AIM_LAST` lets the visitor's share of the blows grow from a half to about three quarters.

Run without drawing at 16:9, whole songs, for Thomas starting with 27 health (he comes in with 24 to 30, mostly 24 or 25). The same players as in `small-thomas.md`:

| Player | Emptied his health | Their share of the blows | Squashed them : him, per song |
|---|---|---|---|
| beginner | 1 of 22 songs | 59 to 66 % | 10 : 2 |
| casual | 0 of 17 | 61 to 67 % | 8 : 2 |
| mashing keys | 2 of 18 | 58 to 81 % | 10 : 2 |
| good | 3 of 14 | 52 to 72 % | 5 : 2 |
| strong | 6 of 6, after 78 to 94 s | 44 to 68 % | 3 : 3 |
| very strong | 4 of 4, after 83 to 95 s | 51 to 83 % | 3 : 3 |

So most fights last the whole song, which is what Thomas wants, and whoever beats him does so in the last half minute. From 24 health the good one would
have done it in 5 of 14. Emptying his health won the fight when this was measured; now everybody is left with the score, which counts K.O.s and not blows: falling on the keys is what loses it for them.
To turn it: `FIN_HP_OUT` (with 4, and without the second wind, the good one beat him in 9 of 29) or `FIN_HP_HIT`.
In the browser: all three verdicts, K.O. by a kick and on the keys, Esc and leaving during the last chord, and the music to its last second. Thinking
costs about 0.5 ms a step. How it feels for a person has not been measured.

## Another version of the piece

`python scripts/import-piece.py "<project.json>" "<Play.html>"` writes the notes. The recording (`audio/wildfire-reverie.m4a`) has to be made
from the same notes.
