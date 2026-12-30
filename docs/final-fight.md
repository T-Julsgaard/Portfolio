# The last fight

Built 2026-12-30, and redone the same day: the first version had wide made-up blocks to stand on and a second plane in the sky, and Thomas
wanted neither. **What one stands on are the notes of the piece, every one of them, and it happens in the picture on the Piano page.**
Desktop only, like the fight it ends (`small-thomas.md`, "The fight"). Code: the block `THE LAST FIGHT` in `index.html`, everything called
`FIN*` / `fin*`. The piece itself, its notes and the falling notes on the page: `facets.md`, "Thomas's own piece on Piano".

## What happens

1. Thomas's health (`FGT.hp`) falls to `FGT_LAST`. They must have fought on at least 4 pages before (`FGT_ROUND`). `finCall`, asked every frame by `fgtTravel`, waits for a quiet moment and opens
   Interests > Piano. The recording starts, from the very beginning of the piece (`FIN.st` = `page`).
2. After 1.8 s `finRise`: both leap into the picture, and the camera zooms in on it (`rise`, `FIN_RISE` seconds) until the keyboard runs from
   one side of the window to the other.
3. `on`: they fight on the notes. Whoever is squashed comes back from above, as often as it takes: Thomas wants to hear his piece to the end
   (the visitor had three lives until 2026-12-30). A visitor who is squashed gives him a point, he himself also loses health.
4. `end`, in one of two ways. His health is gone: K.O., the music dies away and the notes stop. Or the piece is over (`finSong`, at its last
   note, `plan.end`): the score decides between YOU WIN, THOMAS WINS and DRAW, and the last chord rings out in full (`FIN.song`).
   The score is the one of the whole fight, from the pages on.
5. `back`: out to the page, where he claps and bows, or cheers.

Esc, another page and Roam all end it early. Doing nothing does not, unlike on the pages: one may just listen. Esc takes the way `back`; a page change and Roam put everything away
at once (`finKill`). A page change has to end the whole fight with it (`finLeave`): his health is still low, so `finCall` would take the visitor
straight back to Piano. It did until 2026-12-30. The same goes for leaving Piano before the camera zooms in; whoever leaves on the way there is
let go after 8 s. In the picture keys, wheel and buttons cannot turn the page, only the browser can. If the recording or the notes are not loaded, `finReady` is false and the health bar simply runs out on the page.
Loading starts when his health is under 85 (`finPrep`).

## One world

The picture never moves. The mesh of the last fight is laid exactly over the page's (`finPlace`, from `F.vPlane`), and at `FIN.p` = 0
it looks like it: same colours, same keyboard height, same 3.4 seconds of music (`FIN_SHOW`, `rollDraw`). While the camera zooms in (`finZoom`,
through the tangent of half the angle, not by dividing the angle; `finCamera` slides it in front of the picture) the picture opens upwards,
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
**How loud** (`FIN_VOL`, `finSound`): the music bar's slider counts here too, times 1.4 (+3 dB), and never below 0.02, so that the piece still comes through when
somebody has turned it far down (the user's wish: "a little louder, not too much"). At the default that is 0.042 against 0.03 for the songs. Slider at zero or mute is silence.
`finSound` sets it every frame until `finKill`, which gives the element back to `followSlider`. Before that, the recording on the Piano page stayed silent after a K.O.
The file is fetched whole and played from a blob: `python -m http.server` cannot send a file from the middle, and seeking would silently
go back to 0.

## The notes

- **Every note is a line** (`finPlan`, `finKey`, `finTops`): `budFlat` of kind `note`, as wide as its key, as tall as it is long (at least 0.55),
  and its lower edge reaches the keys when it sounds. Nothing is widened, merged, moved or left out. About 100 are on
  screen. Solid from above only: up through them with a jump, down with S.
- `finTops` moves them once per frame and carries whoever stands on one.
- **A near miss is caught** (`FIN_GRAB`, `finReach`, `finLedge`, `finPull`, 2026-12-30; the user's wish). Whoever comes down with his feet less than 2.1 below
  the top of a note, half his height, and at most 0.95 beside it, gets hold of the edge and pulls himself up by himself. It takes 0.17 s for a
  hair's breadth and 0.38 s for all of it. The note goes on falling and takes him along (`pull` in `fgtMove`, `clip.up`). Only once his
  jumps are spent or while W is held, so that it never takes a jump away from anybody, and not with S held. Not on red notes, nor on one that has
  less than 0.9 s left. Nobody stays hanging here, unlike on the pages. The same rule for both: `fgtSim` and the ghosts know it.
- The camera does not look up after them as it does on the pages (`fgtLook`): the picture fills the window, and the notes come down to them anyway.
- **Red ones**: 24 in the piece, the first after 11 s. Of the loudest (`FIN_LOUD`) those at least 0.9 s apart; they nearly all come from Agitato on,
  so in the quiet parts the loudest note around is red too, `FIN_APART` seconds from any other. In their own place and at the same speed as the rest. Not to stand on, and
  touching one throws a fighter down (or up, if he came from above).
- **The keys** squash (`finSquash`, `finBurst`): a point for the other one, and `FIN_HP_OUT` if it was Thomas. The sides are walls (`finEdge`).
- **The upper edge is a ceiling** (`finTop`, `finRoof`, 2026-12-30; the user's wish: nobody gets out of the picture, and it is harder that way). Heads stop `FIN_ROOF` under
  the edge. A jump simply ends there; whoever is knocked against it hard comes back down with a bump. Before, the visitor's stand-in had
  his head out of sight 12 to 27 % of the time at 16:9, and both could be out of it completely. Only going up is stopped: `finSpawn` still drops them in from above. The same rule for
  both, and Thomas reckons with it: in `fgtSim`, in `finGhost`, and in `finLedge` (no catching hold of a note whose top is above it). For the ghosts it rises with the
  keys, as their notes stand still. It follows `BUD.vt`, so it fits every window (feet at most 13.65 at 16:9, 11.65 at 2560 x 1080).
- **The last bars**: in the last `FIN_SAFE` seconds there is hardly a note left to land on, so the keys become a line like any other (`FIN.floor`), and the
  line above them glows. Otherwise both would be squashed at the end of every song, whatever they did.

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

| Player | Beat him | Their share of the blows | Squashed them : him, per song |
|---|---|---|---|
| beginner | 1 of 22 songs | 59 to 66 % | 10 : 2 |
| casual | 0 of 17 | 61 to 67 % | 8 : 2 |
| mashing keys | 2 of 18 | 58 to 81 % | 10 : 2 |
| good | 3 of 14 | 52 to 72 % | 5 : 2 |
| strong | 6 of 6, after 78 to 94 s | 44 to 68 % | 3 : 3 |
| very strong | 4 of 4, after 83 to 95 s | 51 to 83 % | 3 : 3 |

**This was measured before they could catch a note.** With that, a clumsy player who does nothing but climb fell 0 times in a song instead of 6, and Thomas 0 instead of 2. With blows
as well it was 2 and 1 instead of 3 and 3, and he lost about as much health (21 % against 19 %). One song each, so no more than a hint. Expect
fewer falls on both sides and more draws; `FIN_GRAB.up` turns it down.

So most fights last the whole song, which is what Thomas wants, and whoever beats him does so in the last half minute. From 24 health the good one would
have beaten him in 5 of 14. Those who do not are left with the score, which counts K.O.s and not blows: falling on the keys is what loses it for them.
To turn it: `FIN_HP_OUT` (with 4, and without the second wind, the good one beat him in 9 of 29) or `FIN_HP_HIT`.
In the browser: all three verdicts, K.O. by a kick and on the keys, Esc and leaving during the last chord, and the music to its last second. Thinking
costs about 0.5 ms a step. How it feels for a person has not been measured.

## Another version of the piece

`python scripts/import-piece.py "<project.json>" "<Play.html>"` writes the notes. The recording (`audio/wildfire-reverie.m4a`) has to be made
from the same notes.
