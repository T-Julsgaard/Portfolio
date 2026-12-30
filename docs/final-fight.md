# The last fight

Built 2026-12-30, and redone the same day: the first version had wide made-up blocks to stand on and a second plane in the sky, and Thomas
wanted neither. **What one stands on are the notes of the piece, every one of them, and it happens in the picture on the Piano page.**
Desktop only, like the fight it ends (`small-thomas.md`, "The fight"). Code: the block `THE LAST FIGHT` in `index.html`, everything called
`FIN*` / `fin*`. The piece itself, its notes and the falling notes on the page: `facets.md`, "Thomas's own piece on Piano".

## What happens

1. Thomas's health (`FGT.hp`) falls to `FGT_LAST`. `finCall`, asked every frame by `fgtTravel`, waits for a quiet moment and opens
   Interests > Piano. The recording starts, from the very beginning of the piece (`FIN.st` = `page`).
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

`FIN.tau` is seconds since the first note of Reverie. Thomas wants the whole piece, from the start: it builds up as he wrote it, and a short
fight may be over before Agitato, 48 s in (until 2026-12-30 the last fight began there). It runs by itself and is drawn towards the sound file (`finSound`); without sound it just runs. Where
a note is follows from it. After `plan.len` (107 s) the piece starts again on a second `<audio>`, while the first lets its last chord ring.
The file is fetched whole and played from a blob: `python -m http.server` cannot send a file from the middle, and seeking would silently
go back to 0.

## The notes

- **Every note is a line** (`finPlan`, `finKey`, `finTops`): `budFlat` of kind `note`, as wide as its key, as tall as it is long (at least 0.55),
  and its lower edge reaches the keys when it sounds. Nothing is widened, merged, moved or left out. About 100 are on
  screen. Solid from above only: up through them with a jump, down with S.
- `finTops` moves them once per frame and carries whoever stands on one. Nobody hangs from an edge in here.
- **Red ones**: 24 in the piece, the first after 11 s. Of the loudest (`FIN_LOUD`) those at least 0.9 s apart; they nearly all come from Agitato on,
  so in the quiet parts the loudest note around is red too, `FIN_APART` seconds from any other. In their own place and at the same speed as the rest. Not to stand on, and
  touching one throws a fighter down (or up, if he came from above).
- **The keys** squash (`finSquash`, `finBurst`): a life, or `FIN_HP_OUT`. The sides are walls (`finEdge`).

## His head

`finThink` replaces `fgtThink`. All notes fall at one speed, so `fgtSim` lets them stand still, makes him fall that much slower, looks only
at what a jump can reach (`FIN.near`) and keeps away from the red ones. A place is worth less the sooner it reaches the keys; after that,
the nearer to the visitor the better.

Bitten once: a `//` comment in the middle of a line of `fgtSim` swallowed the code behind it, the second jump. It is still valid
JavaScript, so the syntax check says nothing. The symptom was that Thomas never planned a double jump, on the pages either. Comments go at the end of a line.

## Checked how

Rules and both heads were run without drawing, levels 1 to 6, windows from 4:3 to beyond 2:1 (120 s per case, from Agitato on), and again over
the whole piece at 16:9. With nobody to fight him he was never squashed. Against his own head he was squashed 0 to 3 times per case and lost
27 to 45 health a minute, so the 30 he has left last for about 40 to 65 s. A visitor who does nothing is squashed about every 6 s. Notes and
sound in the browser: within 0.03 s of each other, also after the piece has started again. Difficulty for a person, feel and frame rate have not been measured.

## Another version of the piece

`python scripts/import-piece.py "<project.json>" "<Play.html>"` writes the notes. The recording (`audio/wildfire-reverie.m4a`) has to be made
from the same notes.
