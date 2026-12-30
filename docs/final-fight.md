# The last fight

Built 2026-12-30, and redone the same day: the first version had wide made-up blocks to stand on and a second plane in the sky, and Thomas
wanted neither. **What one stands on are the notes of the piece, every one of them, and it happens in the picture on the Piano page.**
Desktop only, like the fight it ends (`small-thomas.md`, "The fight"). Code: the block `THE LAST FIGHT` in `index.html`, everything called
`FIN*` / `fin*`. The piece itself, its notes and the falling notes on the page: `facets.md`, "Thomas's own piece on Piano".

## What happens

1. Thomas's health (`FGT.hp`) falls to `FGT_LAST`. `finCall`, asked every frame by `fgtTravel`, waits for a quiet moment and opens
   Interests > Piano. The recording starts at Agitato (`FIN.st` = `page`).
2. After 1.8 s `finRise`: both leap into the picture, and the camera zooms in on it (`rise`, `FIN_RISE` seconds) until the keyboard runs from
   one side of the window to the other.
3. `on`: they fight on the notes. The visitor has three lives, Thomas what is left of his health.
4. `end`: K.O., or THOMAS WINS. The music dies away and the notes stop. `back`: out to the page, where he claps and bows, or cheers.

Esc, 30 idle seconds, another page and Roam all end it. Esc and idling take the way `back`; a page change and Roam put everything away
at once (`finKill`). If the recording or the notes are not loaded, `finReady` is false and the health bar simply runs out on the page.
Loading starts when his health is under 85 (`finPrep`).

## One world

The picture never moves. The mesh of the last fight is laid exactly over the page's (`finPlace`, from `F.vPlane`), and at `FIN.p` = 0
it looks like it: same colours, same keyboard height, same 3.4 seconds of music (`FIN_SHOW`, `rollDraw`). While the camera zooms in (`finZoom`,
through the tangent of half the angle, not by dividing the angle; `finCamera` slides it in front of the picture) the picture opens upwards,
the keys get lower and 6 seconds fit in. A black sheet (`finMesh`) grows with it and writes depth, so the page's letters disappear behind it.

- **Arena units**: the fighters' own, 4.2 to a head. The view is `FIN_WIDE`*2 wide, or more if that would make it lower than `FIN_HALF`*2.
  On the page it is about 73 wide, so they come a little closer. `BUD.vt/vw` hold the arena's size until `finReturn` puts the page's back.
- `FIN.k` is one arena unit in page units, `FIN.cx cy` the middle of the arena on the page.
- **`FV`** is how figures and sparks get onto the page: their scale and where their middle is. It is 1, 0, 0 except here, and goes to
  the arena's as p goes to 1, so both seem to keep their size while they shrink into the picture. Whatever draws a fighter or a spark has to use it
  (`budDraw`, `fgtShow`, `fgtFx`).

## Time

`FIN.tau` is seconds since Agitato. It runs by itself and is drawn towards the sound file (`finSound`); without sound it just runs. Where
a note is follows from it. After `plan.len` the last part starts again on a second `<audio>`, while the first lets its last chord ring.
The file is fetched whole and played from a blob: `python -m http.server` cannot send a file from the middle, and seeking would silently
go back to 0.

## The notes

- **Every note is a line** (`finPlan`, `finKey`, `finTops`): `budFlat` of kind `note`, as wide as its key, as tall as it is long (at least 0.55),
  and its lower edge reaches the keys when it sounds. Nothing is widened, merged, moved or left out. About 100 are on
  screen. Solid from above only: up through them with a jump, down with S.
- `finTops` moves them once per frame and carries whoever stands on one. Nobody hangs from an edge in here.
- **Red ones**: 16 of the 49 loudest, at least 0.9 s apart, in their own place and at the same speed as the rest. Not to stand on, and
  touching one throws a fighter down (or up, if he came from above).
- **The keys** squash (`finSquash`, `finBurst`): a life, or `FIN_HP_OUT`. The sides are walls (`finEdge`).

## His head

The same as on the pages (`fgtPlan`, see `small-thomas.md`): he plays his ideas through with two ghosts by the real rules. Three things
are different in here.

- **The ghosts know the notes.** `finFrozen` copies those within reach as they are when he looks, the red ones too (`L.sky.hot`), because the
  real ones move on while he thinks. All notes fall at one speed, so for the ghosts they stand still, the keys come up instead, and whoever is
  in the air falls `FIN.v` slower (`finGhost`, `fgtSim`). Walls, keys and red notes hit them as they hit the fighters (`finBurns`, `finBurn`).
  **A new rule in `finTops`, `finEdge` or `finHot` has to go into `finGhost` too**, or he misjudges it. Nothing that can be seen, heard or
  counted may happen while `FGT.dry` is set.
- **Climbing.** `finWays` lists every jump from where he is, the best first: how long that note will last, then how near it is to the
  visitor. The best few go into the fight as ideas of their own. `finWorth` adds time left, height, the visitor's trouble, and who is in the
  air with nothing below (`FIN_MIND`). Before `fgtSim` is asked in here, `finLook` has to pick the notes a jump can reach (`FIN.near`): there are about 100.
- With nobody near, or no idea that gets him home, `finThink` does only the climbing and keeps away from the red notes.

## Checked how

The fight was run without drawing, rounds of three lives against 27 health. The test players see him late, as people do, and think
ahead like he does, only worse (`FGT_MIND` with other values).

| Player | Thomas | Player |
|---|---|---|
| very strong (0.24 s late, 9 ideas) | 30 | 4 |
| stronger still (0.2 s, 18 ideas) | 15 | 12 |
| does nothing | 43 | 0 |

His earlier head in here lost 0 to 16 to the first of them. In a 4:3 and a very wide window it is the same. Winning, losing and Esc led back to the page
properly in the browser. Thinking costs about 0.5 ms a step. How it feels for a person has not been measured.

## Another version of the piece

`python scripts/import-piece.py "<project.json>" "<Play.html>"` writes the notes. The recording (`audio/wildfire-reverie.m4a`) has to be made
from the same notes, and `sections` needs an `Agitato`, or `finPlan` has no place to start.
