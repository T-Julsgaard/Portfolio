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

`finThink` replaces `fgtThink`. All steps fall at one speed, so `fgtSim` lets them stand still and makes him fall that much slower. A place is
worth less the sooner it reaches the keys; after that, the nearer to the visitor the better.

## The picture

One instanced mesh (`finMesh`, `finBox`) of rounded rectangles with one shader, in page units; the glow is drawn by the shader, because the
page runs without bloom. `renderOrder` -3 keeps it behind the figures. At most `FIN_MAX` boxes.

## Checked how

Rules and both heads were run without drawing, 300 s per case in a nearly square window (levels 1 to 6) and 180 s per case at 16:9
(level 3). With nobody to fight him he was squashed 0 times in the first and twice in the second, where the two hands are further apart.
Against his own head he was squashed 1 to 5 times per case and lost 28 to 41 health a minute, so what he has left lasts for
35 to 60 s. A visitor who does nothing is squashed about every 6 s. Notes and sound stayed within 0.02 s of each other in the browser. Difficulty for a person, feel and frame rate have
not been measured.

## Another version of the piece

`python scripts/import-piece.py "<project.json>" "<Play.html>"` writes the notes. The recording (`audio/wildfire-reverie.m4a`) has to be made
from the same notes, and `sections` needs an `Agitato`, or `finPlan` has no place to start.
