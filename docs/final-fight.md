# The last fight

Built 2026-12-30. Desktop only, like the fight it ends (`small-thomas.md`, "The fight"). Code: the block `THE LAST FIGHT` in
`index.html`, everything called `FIN*` / `fin*`. The piece itself, its notes and the falling notes on the Piano page: `facets.md`,
"Thomas's own piece on Piano".

## What happens

1. Thomas's health (`FGT.hp`) falls to `FGT_LAST`. `finCall`, asked every frame by `fgtTravel`, waits for a quiet moment and opens
   Interests > Piano. The recording starts at Agitato (`FIN.st` = `page`).
2. After 1.8 s `finRise`: both leap, the camera goes in and up (`rise`, `FIN_RISE` seconds) until only the keys and the notes are left.
3. `on`: they fight on the notes. The visitor has three lives, Thomas what is left of his health.
4. `end`: K.O., or THOMAS WINS. The music dies away and the notes stop. `back`: down to the page, where he claps and bows, or cheers.

Esc, 30 idle seconds, another page and Roam all end it. From up there Esc and idling take the way `back`; a page change and Roam
put everything away at once (`finKill`). If the recording or the notes are not loaded, `finReady` is false and the health bar simply runs
out on the page. Loading starts when his health is under 85 (`finPrep`).

## Two planes

Everything is reckoned in page units, as in the ordinary fight. The arena is a second plane through the same station, `FIN_TILT`
(1.27 rad) above the page (`FIN.arena`, fixed). The fighters' plane is `FIN.up`, tilted by `FIN_TILT*p` along with the camera, so they lie in
the page at p = 0 and in the arena at p = 1. **Whatever draws a fighter or a spark uses `FIN.up||sideNav.F`** (`budDraw`, `fgtShow`, `fgtFx`).
The view is narrowed (`finZoom`, through the tangent, not by dividing the angle) until half its height is `FIN_HALF`; `BUD.vt/vw` hold the
smaller values until `finReturn` puts the page's back from `FIN.keep`.
The tilt has to be larger than half of both views together, or the page stays in the picture.

## Time

`FIN.tau` is seconds since Agitato. It runs by itself and is drawn towards the sound file (`finSound`); without sound it just runs. Every
position is a function of it. After `plan.len` the last part starts again on a second `<audio>`, while the first lets its last chord ring.
The file is fetched whole and played from a blob: `python -m http.server` cannot send a file from the middle, and seeking would silently
go back to 0.

## The notes

- **Steps** (`finPlan`, `finStep`): per `FIN_ROW` seconds and hand, the most important note, with close neighbours in one step, 5.2 to 9.5
  units wide. They are `budFlat` lines of kind `note` with a time `t`, and their upper edge reaches the keys when the note
  sounds. `finTops` moves them once per frame and carries whoever stands on one. Solid from above only, like all lines.
- **The other notes** are drawn faintly and true to scale, and touch nobody.
- **Red ones**: the loudest, at least 1.15 s apart, 15 per round. They fall `FIN_FAST` times as fast, or they could never reach somebody
  who rides down on a step. Their lane lights up before they come.
- **The keys** squash (`finSquash`, `finBurst`): a life, or `FIN_HP_OUT`. The sides are walls (`finEdge`).

## His head

The same as on the pages (`fgtPlan`, see `small-thomas.md`): he plays his ideas through with two ghosts by the real rules. Three things
are different up here.

- **The ghosts know the notes.** `finFrozen` copies the steps as they are when he looks, because the real ones move on while he thinks.
  For the ghosts these stand still, the keys come up instead, and whoever is in the air falls `FIN.v` slower (`finGhost`, `fgtSim`).
  Walls, keys and red notes hit them as they hit the fighters (`finBurns`, `finBurn`).
  **A new rule in `finTops`, `finEdge` or `finHot` has to go into `finGhost` too**, or he misjudges it. Nothing that can be seen, heard or
  counted may happen while `FGT.dry` is set.
- **Climbing.** `finWays` lists every jump from where he is, the best first: how long that step will last, then how near it is to the
  visitor. The best few go into the fight as ideas of their own. `finWorth` adds time left, height and the visitor's trouble (`FIN_MIND`).
- With nobody near, or no idea that gets him home, `finThink` does only the climbing and steps aside for the red notes.

## The picture

One instanced mesh (`finMesh`, `finBox`) of rounded rectangles with one shader, in page units; the glow is drawn by the shader, because the
page runs without bloom. `renderOrder` -3 keeps it behind the figures. At most `FIN_MAX` boxes.

## Checked how

Rules and heads were run without drawing, rounds of three lives against 27 health, at 16:9. The test players see him late, as people do,
and think ahead like he does, only worse.

| Player | Thomas | Player |
|---|---|---|
| very strong (0.24 s late, 9 ideas) | 11 | 1 |
| stronger still (0.2 s, 18 ideas) | 4 | 3 |
| nearly perfect (0.15 s, 26 ideas) | 11 | 5 |

His earlier head up here lost 0 to 3 to the first of them. A visitor who does nothing loses a round in about 17 s. In the browser winning,
losing, Esc and another page all led back properly. Thinking costs about 0.5 ms a step, 6 ms at most. How it feels for a person has not been measured.

## Another version of the piece

`python scripts/import-piece.py "<project.json>" "<Play.html>"` writes the notes. The recording (`audio/wildfire-reverie.m4a`) has to be made
from the same notes, and `sections` needs an `Agitato`, or `finPlan` has no place to start.
