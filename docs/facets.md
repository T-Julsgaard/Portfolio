# Facets and assembled stops (covers, buttons, cards, video, contact)

## 2026-12-31: The sheet music

Thomas's own piece can be seen in two ways, chosen on its own line in the tracklist: **Synthesia / Sheet music**. Synthesia
(the falling notes) is the default, the user's choice after a day with the sheet music first. The last fight always takes the falling notes. The pages are fetched as soon as
the piece is chosen, so they are there when one switches.

**The choice.** `SHEET.view` is what the visitor likes, `F.view` what this facet shows (`'sheet'` or `'notes'`). `buildCoverLayout`
lays the words out after the caption (`vview` on the items, button kind `vview`) and centres the whole line.
`facetGoVideo(F,vi,view)` does both changes: another recording, or the other view of this one. While the piece plays
(`F.vOn&&F.vLive`) only `F.view` changes, so the music goes on and the paper opens over the falling notes or uncovers them.
Otherwise the still re-assembles as for any other recording. `vidArt(F)` names the still: `score` for the sheet music.

**The still** `ASCII_COVERS.score` is the opening of the piece sampled into the same 34 x 16 cells, five of them `-` lines per staff. It has
no photograph, so `F.photoKey` is null; the photo block in `updateFacet` therefore also runs for `F.tiles`, or the photograph
of the recording before it would never fold away.

**How it looks** (the user's wishes, after a first version that looked handwritten, on cream paper, with a title, Italian words, a frame of
characters and a page that curled over: "trying too hard to be like Beethoven"). White paper, black ink, one line width, straight flags, the
numbers in EB Garamond (the user's choice; first they were in IBM Plex Mono). No title, because the piece has no name yet, and no name of the composer. Nothing that was not played: no slurs,
dynamics or words, only the tempo. No characters round the paper. Keep it that way.

**The paper** (`F.sh`, `buildSheet`, `updateSheet`) is one plane with one shader, over the film and under the glyphs. It is larger than the
picture (`sheetSize`): from the subtitle to the tracklist and at most 60% of the window, on phones the width of the picture.
`sheetPlace` follows a window that changes its shape. All lengths in the shader are staff spaces.
- **A page change** is a wave from the upper left (`wave`). Each cell of a grid shows the old page, then the old page as characters, then the next
  one as characters, then the next page (`typed`: how much ink a cell holds is its place on the ramp of `rollAtlas`). The paper opens and
  closes with the same wave (`uOpen`), and the still's cells go where it has come.
- The new page begins in the upper left, where one reads on, while the last notes in the lower right are still there. So
  `sheetPage(t)` starts `SHEET.lead` (0.75 s) before the first beat of the next page. The wave runs on its own clock, so a pause never
  leaves a page half changed. Playing again after the end brings back page 1 in the same way.
- Two textures at most: this page and the next (`sheetTex`, `sheetKeep`). Red is ink, green the staff lines. The next page is
  drawn 350 ms after a change. Drawn only when it is needed it could cost a frame in the middle of the music.
- Sounding notes turn red. Every head knows its note in `wildfire-reverie.json` (`notes` in the pages: index, x, y).
- No pause sign and no dimming (`updateVideoPause`): one may want to read a page while it is paused.
- The film plane stays hidden and `rollShow` rests while the paper covers it. Without that, PLAY showed a flash of falling notes.
- Colours in the shader are linear and go through the ACES curve of the blit, which makes a light grey of 1. So the paper is 1.9 (`PAPER`), on phones 1,
  as their target holds no more. `cover` darkens half-covered pixels, otherwise stems and staff lines vanish at page size.
- Reduced motion: no wave, only a short cross-fade.
- If the pages cannot be loaded the view falls back to the falling notes.
Thomas stands on the paper's upper edge while it is open (`budPaper`).

**The score** was transcribed by hand from the recording's notes, in 12/8 (all of them are triplets of a 4/4 grid), 64 bars:
`scripts/reverie_score.py`. `scripts/reverie_signs.py` draws clefs, notes and rests and takes the numbers from `fonts/EBGaramond-Regular.ttf` (needs
`fonttools`), with a little ink added all round (`fatter`), since the regular weight is too thin beside the notes. `python scripts/engrave-piece.py` sets the pages and writes `audio/wildfire-reverie-sheet.json` in a second. It pairs every written
note with a played one and stops at the first that does not fit, so the sheet cannot drift away from the recording. If the recording changes,
change the score and run it again. Eight pages of 127 x 56 staff spaces, two systems of four bars each; the same pages for desktop and phones.
`ASCII_COVERS.score` is sampled from page 1; make it anew when that page changes.

## 2026-12-30: Thomas's own piece on Piano

The third `vids` entry is a sound file with `roll:true`. There is no film of it. `bindRoll` gives the video plane a
render target (1280x720, 854x480 on phones). `rollShow` draws the same mesh as the last fight into it with an
orthographic camera. Disposing the map frees the target and mesh. Only the little sheet of letters (`rollAtlas`,
Share Tech Mono if ready, otherwise monospace) stays. At page size a note is three letters across on a white
key, two on a black one. The left hand has cooler, quieter ink. The keys have a coarser grid here too, with
extra room between them on phones. A played key lights up in `@#` for the length of the sound. Three loose
letters rise from each strike and burn out in 0.4 s. Reduced motion leaves out the sparks and holds the letters still.
At page size the black keys are plain black and the white ones brighter than in the fight (`keyInk`, by `uFine`); otherwise the keyboard is one grey band.
The still picture before PLAY (`ASCII_COVERS.reverie`, `COVER_PHOTOS.reverie`) is this drawing at 60.4 s, 768x432. When the drawing changes, remake it.
The sound file is the clock (`F.vEl` is an `<audio>` element, which has the same `play`,
`paused`, `ended` and `currentTime` as a video), so pausing, switching and the end need nothing of their own.
Notes, beats and sections come from `audio/wildfire-reverie.json` (`PIECE`, `loadPiece`), fetched when the
picture is hovered or played. The plane waits for them in `facetPlayVideo` before it replaces the still.
`scripts/import-piece.py` makes that file from a project saved in Play.html; the recording has to be made from
the same notes. Thomas listens at the right edge of the subtitle (`budListen`, see `small-thomas.md`).
Only the audio clock drives his pose. Loading the notes has no effect on his animation.
Captions of a tracklist (`switchArrows:false`) share one size, that of the longest line.

## 2026-12-30: Small Thomas on Piano and Chess

The two Beethoven entries point to separate dances through `vids[].ballet`. The in-scene video
sets the timing until it ends, when Thomas starts his claps and two bows. On Chess, keep
`updateChessBoard` before `updateBuddy` and the silhouette mask after it. The fixed `#cb-layer` includes the controls in both profiles. Desktop leaves
the board projection unchanged with a 10 px gap below the player bar.
`budMask` also serves Contact with its original panel offsets.

`cvRequest` queues manual presses from clicks and arrow keys, and `cvTick` works them off at once, one per frame. `cvPress`
applies the action; the button moves for the visitor's presses only, not for the autoplay. Keyboard autorepeat is
limited to two outstanding presses. A game change or leaving the board clears pending requests.
Thomas no longer presses the keys (until later the same day every move waited for him to land on one). He watches from the side columns and
now and then crosses the board over the pieces; the autoplay waits for him meanwhile, the visitor's presses do not. See `small-thomas.md`.

## 2026-12-29: living research figures, chess page, pausing films

**Research figures** (`RESEARCH_ART`, `LIVE_ART`). Each figure is a brightness for every cell at time t:
`cell(c,r)` works out once what a cell shows, `at(cell,t)` gives 0..1. `updateLiveArt()` plays it on the
page's own characters at `DEMO_TICK`; cells that are dark at first are laid out as ghosts (`gh`). Each acts
out its paper: five of seven neighbours recover the secret; all colourings are tried one by one; a line
finds the whole-number points of a curve; the APN table is checked row by row. They were still before.
They start the moment the page is up: `start` is the point in the loop where the assembled picture begins
to change (the same picture as `still`), so there is no wait. A pause before the start was rejected.
Reduced motion keeps the still. The section has no `body` line any more.

**Chess** (`buildChessLayout`, `drawChess`). Board left, "Favorite wins" as a table right, and an invitation
set exactly as wide as its CHALLENGE ME button. The board is a canvas in chess.com's look: green and cream
squares, coordinates, yellow last move, neo pieces from `images.chesscomfiles.com` (`cbLoadPieces`, called when
the page is built). A board drawn in characters was tried and rejected; keep the colours. `PIECE_PATH`
silhouettes stand in for a piece that fails to load, and `chessCover()` samples them at 12 x 8 characters a
square for the version the page assembles. A game plays by itself (`cvTick`), rests, and the next one
follows; stepping stops it. Phones keep their own placement and controls and show the same canvas.

**Chess Review's scene** (`DEMOS.chess`) replays the bullet win against Nixkram, seen from Black. Evaluation
bar left, then the board, then only the names and the last three moves. It uses `cols:48`: a scene
with `cols` draws in the first columns of the shared grid and fills the same width with larger characters.

**Volunteering** (`buildRolesLayout`, `staticList`). A row per role between thin rules: dates (`when`) in their
own column, then role (`h`), place (`org`) and task (`d`). Upright phones put the dates on top.

**Films** (`facetPlayVideo`, `updateVideoPause`). The picture is a button (`vtap`). A click pauses and shows two
bars of `#`, which stay; the next click plays, and a triangle spreads out and fades. Hovering shows no sign.
The still (or the live scene) stays until the film has delivered a frame (`F.vLive`), then the film fades in on
top of it: a video texture without a frame is black. The still is never folded away under a film. The music
bar stays quiet during a pause and returns when the film ends or is left.
Both piano recordings are stabilised (vid.stab, smoothing 22, Gaussian path, 5% crop); the originals are in
git before this change.

**Buttons** light up their own characters through `buttonOf()` (`bref`), not by `kind`: two links on one
page share a kind, which made one button glow for both.

## 2026-12-29: button plates, paper links

`layBtnRow()` no longer fills buttons with `#`: at 4 px a cell those labels were hard to read. A cell is
now a solid tile (`tileGeo`, private-use characters from `BTN_TILE`), so it is still one glyph that flies
and is counted like any other. The low four bits say which quarters are filled; that doubles the
resolution, used to fill in the bends of a letter. Only bends: cutting square corners made D read as O.
`BTN_TILE+16` is two cells wide and builds the solid top and bottom rows at half the glyphs. Cells are
0.165 (phones 0.178), with `BTN_PAD` 2 empty columns at the sides. Plates (`b.plate`) rest at a calm grey
and turn white under the pointer; the old scale "pop" on DOWNLOAD is gone, since scaling tiles thins the
letters. Titles still use `#` stencils.

READ PAPER leads to the published paper, never to the PDF in a repository: Figshare (by DOI, so a new
version or title keeps working) for Erdos 45, Erdos 677 and 8-bit APN; arXiv for secret sharing.

## 2026-12-29: direct hand-over, faster images

Pages and entries now turn into each other through `flowIn()` (see "Page change" in `journey.md`).
`updateTimelineMotion`, `scrollMove`, `scrollExit`, `TL_MS`, `far` extras and the landing are gone;
descriptions of them below are history. `facetIn()` is used only for the first page after ENTER (with
`swirl`), for facets that leave and re-enter the gaze, and for reduced motion. The nearest-glyph order is
computed once per anchor in `assembleStop`, since all entries of a list share one.
Covers start developing 110 ms after a page has landed and take 330/210 ms before the speed setting.
`noNote:true` on a gallery entry leaves out the stop's `body` line: Earlier roles has no references. The
phone's Details sheet then puts the line on each card it holds for instead of above the section.

## 2026-12-29: software projects, AI research, live scenes

`PORTFOLIO_ORDER` is three pages, in this order: Software projects, AI research, Case studies. The
`software` stop is created from `PORTFOLIO_PROJECTS` after it is declared, so a project is an ordinary
entry of an ordinary list page (`gallery` entries with a `project`). `projectStageState`,
`#project-live`, the dossiers, project screenshots/iframes and `projectStageArt()` are gone; every
section below that describes them is history.

Case studies run from Disciplinary Divide through “Wegovy: A Matter of Fact”, AI in Radiology, Which VR-sion of You?,
Autonomous Transport and Plant-Based Meat. The gallery and report links both follow this order.

**Project page** (`buildProjectLayout(p)`) lays out the stencil title, one sentence (`hook`), a live scene,
facts (value over label), then the buttons. Chess Review centers daily users, store rating and GitHub
clones in one row on both profiles. The scene and phone Details share `projectFacts()`. The traffic
charts are gone. The material graph inside the chess replay belongs to the demo and stays in place.

**Live scenes** (`DEMOS`): each is `{still, loop, draw(t,run)}` writing text into a shared 66 x 18 grid
with `dText`. The layout samples a whole loop and claims one terrain glyph for every cell that is ever
inked, so nothing pops in from nowhere and an idle cell is just hidden (`gh`). `updateDemo()` redraws
every 70 ms while the facet holds, swapping geometry and brightness in place. Rules:
- Text past column 66 is cut off. Print the grid as text at a few times `t` when changing a scene.
- Brightness goes through `demoLum()`; plain `L` values never get dark enough to separate a chess
  board's squares from its pieces.
- `still` is the moment shown with reduced motion.
- The small Thomas stands on what is written. Write what should not carry him with `dMass=0`, and give things that are more than a
  row of text an upper edge with `dLedge` (`small-thomas.md`, "Project scenes").
- The chess scene replays a real game from `CHESS_GAMES` with the site's PGN code. Its bar and graph
  come from counting material (`demoGame`); do not label them as Stockfish output.
- WATCH plays Chess Review's film in the scene's place through the normal facet video (`vids`).

**AI research** is one page with four entries. Its figures come from `RESEARCH_ART`, which computes
them and registers them in `ASCII_COVERS`: a ring of seven with five neighbours lit, a decision tree,
an elliptic curve, and the real difference table of x^3 over GF(2^5) (entries 0 and 2 only, which is
what APN means). They have no `COVER_PHOTOS` entry, so they never develop.

## 2026-12-28: Five chess replays with clocks and game links

The fifth game is Julsgaard's one-minute win on time against xoht (2606).
Chess.com's monthly archives supplied all 159 clock readings and restored the
35 missing readings for I_Always_Play_Vienna. The clocks show the time after
each player's last recorded move, including the final position.

`cvLoad` sets the Chess.com link to the selected game's URL. The desktop
match list and mobile picker both call `facetChessGame`. On phones, Details
retains the profile and game links, so the projected mark and match list are
omitted behind the board. The chess facet filled all 1,165 desktop and 666
mobile glyph requests in the browser check.

## 2026-11-30: Welcome portfolio rows

The Welcome facet builds five portfolio rows: Case Studies and the four records
in `PORTFOLIO_PROJECTS`. The four-row window still scrolls to the final entry,
Danish Wind Mapper. The shared project-stage reserve considers the same four records.

## 2026-10-28: ITU specialization

The shared Education ITU Software Design card reads "Specializing in artificial intelligence." Desktop facets and mobile Details use this same gallery blurb.

## 2026-12-21: CV download

Welcome’s DOWNLOAD CV stencil calls downloadCV on pointer or keyboard activation. The Welcome, Experience and Contact panels use the same CV_LINK and native download attribute. Other PDF actions still open in a new tab.

## 2026-10-05: repository traffic row on Chess Review (history; see 2026-12-29)

The shared Chess Review project record owns `traffic.path`, `traffic.url`, and its
Total GitHub clones / Total GitHub views labels. `projectTrafficInfo()` formats
cumulative totals for the entire recorded period and supplies the saved trend bins.
`buildProjectStageLayout()` places the two totals at `PROJECT_SCREEN_TOP + 1.25`,
centered at x=-3.9 / +3.9. Graphs consume no terrain glyphs: the pointer-transparent
`#project-traffic-graphs` layer displays two thin green SVG lines, projected onto
the same facet plane with `cbQuadTransform()`. Its 14.3 x 0.55 world-unit rectangle
is centered at y=`PROJECT_SCREEN_TOP + 0.59`, below the totals and above the video.
It appears only while Welcome project focus and the stage are both holding, follows
camera drift/zoom, and hides on departure or selection changes. Mobile hides this
layer and uses the same SVG generator in the native project footer and Details card.

Each line scales to its own peak with actual bin magnitudes, no three-level
quantization, axes, fills, or grid. Null bins break the line; known zero days remain
on the baseline; isolated observations render as a small point. Missing totals use
`--` and missing trends draw nothing. Refreshes update graph DOM and prepare glyph
layouts for the next selection without retargeting donors or resetting playback.

Real-data validation: Chess uses 1,401 glyphs with 571 clones / 255 views; Entropy
1,614, DocuRAG 1,443, Wind 1,679, Bitcoin 1,594. The maximum reserve remains 1,679;
the 3,434-item Welcome layout leaves 8,155 of the 13,268 glyphs spare. Maximum-safe
totals use 1,437 Chess records. Case Studies content is unchanged. See
`docs/repository-traffic.md` for collection and the history/summary schema.

## 2026-10-05: bounded drag offsets around the selected facet

The static view is reverted. Assembled-stop drag-look uses separate spring offsets
around the existing navigation heading, saturating smoothly at +/-20 degrees yaw
and +/-12 degrees pitch. The combined yaw offset, including optional cursor sway,
stays below F_GAZE_IN, so dragging alone cannot switch away from the selected facet.
Release gently recentres. Arrows, keyboard, mobile selection/swipes and auto tour
retain the original panorama/gaze/handoff behavior. Assembly resets both current
and target offsets; explicit navigation clears the targets. No layout, donor count,
clearing membership or world position changes are introduced.

## 2026-10-05: Chess Review introduction video

`PORTFOLIO_PROJECTS` supports `video` plus `poster` alongside `image` and `live`.
Chess Review uses `videos/chess-review-intro.mp4` and
`images/chess-review-thumbnail.png`, with concise README-based copy and the owner's
1,000+ active Chrome extension users figure. Its stage assembles only the screen frame before
developing into the thumbnail; it no longer assembles the synthetic chess workspace.
`#pl-play` displays a right-facing play triangle made of literal `#` characters in
an aria-hidden, five-row `<pre>` inside a 72 px circular mark in the desktop
projection source (about 46 px on a 1440 px-wide screen). Courier New uses 14 px
type / 8.4 px line spacing to preserve square proportions. Phones use a 56 px
mark with 12 px / 7.2 px type; landscape uses 48 px with 10 px / 6 px type.
The full poster remains clickable; hover highlights the ring and keyboard focus
outlines the mark. Its accessible Play label remains.
The video has native controls, `playsinline`, and `preload="none"`; only a
click starts playback. Playing holds the music bar, pause/end releases it, and
close/project-switch unloads the source. Hidden tabs pause playback. Reopen restores
the poster. All project repository actions now read OPEN REPO, including mobile links.

AST layout validation against the real 13,268-glyph terrain measures Chess 1,353,
Entropy 1,614, DocuRAG 1,443, Wind 1,679, and Bitcoin 1,594. Welcome's 3,437 claims
plus the maximum reserve leave 8,152 spare. Case Studies content is unchanged.


## 2026-09-26: Interests copy and fourth chess game

The shared Interests stop title is now Interests; the Tutor entry says
"Welcoming and guiding the new students". Both reach the mobile Details sheet from
the same JOURNEY data. CHESS_GAMES adds Julsgaard vs I_Always_Play_Vienna (2238),
3+2 Blitz, 2026-09-26. The supplied 35-ply PGN has no clock comments: the viewer
shows the known 3:00 starting time and --:-- after moves, while existing games
keep their per-move clocks. The fourth match-list line is produced by the existing
loop and needs no separate selector wiring.

## v96 - mobile facet fit and native interaction surfaces

Mobile changes presentation, not terrain claims. `assembleStop()` keeps every desktop
layout, donor assignment, cover, absorb/handoff, and glyph count intact, then applies a
phone-only fit: Welcome and gallery covers are height-first; timelines and single facets
also receive a width cap using the real `JOURNEY_FOV`; portrait uses a 0.74 multiplier and
landscape caps its boost against the height left by fixed chrome. Project focus uses the
matching usable-height multiplier. Rotation performs an immediate disassemble/reassemble
and restores the timeline/faced entry plus recording, chess ply, list/detail, and Welcome
project state. This branch must remain behind `MOBILE_UI` so desktop tuned geometry is exact.

Projected glyph content remains the visual assembly, while essential phone interactions
use semantic screen-space companions: a full-screen developed project surface, centered
black chess surface with an unscaled 48 px move-control group, fixed native Contact form, readable Details dialog, and bottom-sheet
read-more card. Contact still assembles its glyph frames; its 16 px fields, local scrolling,
48 px Send, live status, and `visualViewport` keyboard offset are mobile presentation only.

The mobile DOM consumes no terrain glyphs, and v96 changes no Case Studies copy or facet
claims, so the 13,121/13,268 case-stop budget is unchanged. Any later shared content or
builder change still requires the real-data budget procedure below. See `docs/mobile.md`
for gesture, history, safe-area, parity, and verification invariants.

## v95 - complete Welcome return and shared project geometry

Project focus no longer strands the exact GitHub calendar in its terrain-cell state.
`restartWelcomeCalendarPhoto()` runs only after all centre donors have returned exactly,
re-arms the retained `ghcal` tiles and day-cell dissolve clocks, and then lets the normal
photo path develop the calendar again. The commit banner restarts after that re-arm.

Welcome project rows now remain hit-testable whenever their scroll alpha is above `0.001`,
including the highest and lowest rows while they fade at the viewport edge. The same
`b.shown` flag continues to control pointer and keyboard paths.

Every project layout wraps within the same 15.8-unit copy width, then centres the visible
prose box from its actual widest line. Lines remain left-aligned within that box; the
stencil title stays independently centred. Preview top is fixed at `3.10` and action-row
top at `-6.90`. The new DocuRAG copy wraps to four lines,
and the tightest copy-to-preview clearance is Chess at 0.38 layout units. Counts are Chess
1,999, Entropy 1,839, DocuRAG 1,668, Wind 1,904, and Bitcoin 1,819, leaving 7,832 terrain
glyphs after Welcome plus the largest project.

Wind's in-scene develop now uses `projectWindPreviewHtml()` rather than downloading the
11 MB Folium export. The full Pages map is still available through `TRY IT OUT`. Project
screen edge records are tagged `projectFrame` and receive one zero-delay dissolve, while
the inner ASCII screen retains its shuffled timing; this removes the flashing white
perimeter without flattening the develop effect.

## v94 - centred project titles, left-aligned project stories

`buildProjectStageLayout()` still uses the dossier's shared `copyLeft` anchor for every
wrapped prose line. Only the stencil title now derives its x origin from its own measured
width (`-stCols(title) * titleCell / 2`), so it is centred on the project frame without
changing copy wrapping, screen placement, actions, target count, or the project reserve.

## v92 - left-aligned project dossiers and supplied stills

Project focus now shares a single editorial left edge: stencil titles and wrapped body
copy align instead of centring every line independently. Surface copy wraps at 66 columns,
paragraph spacing is explicit, and the preview top follows the last body baseline within a
`1.45..3.10` clamp. Short dossiers therefore bring their screenshots substantially higher;
DocuRAG keeps enough room for its Search / Ask sections. The projected `.pl-shell` border
is removed, while its shadow and tile reveal remain.

Every project primary action reads `TRY IT OUT`. The supplied Entropy Forge and DocuRAG
screenshots live at `images/entropy-forge.png` / `images/docurag.png`, so all three still-
image projects now use the ordinary `image` develop path. Wind's rebased Pages fetch is
cache-busted to dark-controls commit `9291673` and uses `cache:'no-store'`; the subsequent
in-memory/iframe retention is still required for seamless reopen.

Real-layout counts are Chess 1,999, Entropy 1,839, DocuRAG 1,803, Wind 1,904, and Bitcoin
1,819. The 1,999-record Chess reserve plus Welcome's 3,437 claims uses 5,436 of 13,268
glyphs, leaving 7,832 spare.

## v91 - text-first project dossiers and selective surfaces

The five Welcome projects now use explicit project and repository actions built by
`layBtnRow()`. They are solid punched-out terrain stencils—the same implementation as
Piano's PLAY and Contact's SEND—with stable `project-action` / `project-repo` hit kinds.
The primary labels are GET EXTENSION, OPEN PROJECT, TRY IT OUT, OPEN MAP, and PLAY GAME;
every project also shows OPEN REPOSITORY.

Entropy Forge and DocuRAG no longer assemble or open an embedded preview. Their stages
preserve the complete new paragraph-form copy and open the Pages project only when the
visitor activates the primary button. Chess Review replaces its synthetic walkthrough
with `images/chess-review.png`. Wind and Bitcoin remain interactive Pages embeds.
Accordingly, `projectCanPreview()` checks only `image` / `live`, and no-surface layouts
return a null `projectRect`.

The three retained surfaces shrink from `19.4 × 10.91` to `14.8 × 8.325` layout units.
The old DOM action bar is removed because the terrain now owns all links; desktop embeds
render at `1440 × 810` and sample down into the full 720 × 405 surface. Body layout keeps
blank-line paragraph rhythm, and DocuRAG's Search / Ask paragraphs use a brighter level.
The measured maximum is Chess at 2,100 records; with Welcome's 3,437 claims, project
focus uses 5,537 of 13,268 terrain glyphs and leaves 7,731 spare.

## v90 - GitHub Pages for Wind and Bitcoin

Danish Wind Mapper and Bitcoin Miningame now use their own GitHub Pages origins.
Each project record keeps the rebased fetch path so the generated standalone HTML
still develops into the retained sandboxed `srcdoc` surface, but `live` and
`liveBase` now resolve under `t-julsgaard.github.io`. Both records also set
`fullscreen` to the Pages root, so the compact full-screen control is available in
the developed-surface bar. Wind's dark embed patch, 1440x742 desktop sampling, and
full 11 MB Folium artifact are otherwise unchanged.

## v89 - first-visit Welcome typing and ungated facet links

Welcome's keyboard title is now scoped to the first Welcome dock in a page session.
`welcomeTypeThisVisit` decides whether `buildWelcomeLayout()` returns a temporary
`typeTitle` spec or adds the stencil cells to ordinary `items`. The latter path is
the normal facet claim/flight/restore lifecycle and is used on every return visit.
Do not persist `welcomeVisited` in local storage: a reload intentionally restores the
intro moment.

Welcome row visibility and interactivity now share the facet hold boundary.
`updateWelcomeNav()` keeps scroll-window visibility on the item and button records,
but the removed `welcomeIntroReady()` gate must not be reintroduced. Project focus is
also allowed at hold, even if the one-time title is still typing. The banner is the
only subsystem that still reads `welcomeTitleDoneAt()`.

Work/Education `scrollMode` no longer owns wheel deltas. Timeline buttons, list rows,
and keyboard dispatch still call `timelineStep()` and preserve the same handoff and
caret invariants; the global assembled-stop wheel path now controls camera zoom.

## v88 - contact homography and project develop continuity

Contact fields now use a true four-corner world-to-screen projection. For each
`F.fields` rectangle, `updateContactForm()` projects TL/TR/BR/BL and maps a fixed
`CF_DOM_PPU=64` internal input surface through `cbQuadTransform()`. The field's text,
padding, and box are transformed together, so typed copy stays inside the assembled
glyph frame during breathing and off-axis drag-look. Degenerate quads hide the form
for that frame. The previous two-corner translate/scale path must not be restored.

The form still POSTs JSON-style form data to Formspree form `mbdlvnjo`. The endpoint
owner must disable reCAPTCHA for this custom fetch integration (or later add an
explicit reCAPTCHA token flow). A failed request now sets only `Could not send right
now.`; it no longer adds the LinkedIn fallback sentence.

Welcome's project live layer now behaves like the Journey image develop: the surface
is revealed through a staggered 12x7 CSS mask while its `projectScreen` glyphs
dissolve. `projectHtmlCache` avoids repeated fetch/preprocess work, and
`projectLoadedId` keeps the mounted iframe across close/reopen of the same project.
That retention is required for the full Danish Folium document: blanking `srcdoc`
would bring back the white reload edge. Chess starts in the analysis workspace with
only the repository's Old Soviet coach; DocuRAG starts at Search/Ask rather than its
login screen. Real layout counts are Chess 861, Entropy 868, DocuRAG 676, Wind 870,
and Bitcoin 801 of the 13,268-glyph pool.

## v87 - project preview fidelity and controls

Welcome's project art is now first-frame art: each nine-row ASCII composition is a
coarse version of the UI that develops over it. The automatic handoff was shortened
to a 1,150 ms read, 70% of the shared photo stagger, and 80% of the shared tile
duration. These factors apply only to `projectScreen` records.

The projected live bar now owns repository/launch actions only. OPEN REPOSITORY is
always present; Chess adds GET EXTENSION and uses the shorter OPEN REPO label. The
bar X was replaced by `#pl-fullscreen`, shown only for a genuine Pages target, while
the facet's assembled X remains the project-focus close control.

`#pl-frame.pl-desktop` renders a 1440x742 source viewport at half scale. Entropy
Forge consequently uses its >=1080px three-column rack instead of its mobile-first
stack, and DocuRAG retains its desktop navigation. DocuRAG is loaded as rebased
Pages HTML so a narrow embed patch can remove the Preview badge and make the app's
top-right X call its existing mode-switch path. The Danish map uses the requested
full raw Folium artifact rather than `projectWindPreviewHtml()`; Chess uses the real
extension-popup design followed by a static PGN-driven modular analyzer.

Real-data count for these current layouts: main Welcome 3,437 + largest project
variant 870 = 4,307 of 13,268 glyphs, leaving 8,961 spare. The 1,836-record figure
in the v83-v85 history predates the compact v86 stage.

## v86 - project ASCII-to-preview handoff

Welcome projects now use one reading sequence: title and explanation at the top,
then an ASCII screen assembled from terrain, then an automatic develop into the
live 720x405 surface after a 1,700 ms hold. The former proof/metadata bands and OPEN
PROJECT / VIEW CODE stencil controls were removed. `previewDismissed` prevents a
manual live close from reopening until the visitor makes another project selection.
The narrower vertical layout (`PROJECT_STAGE_H=19.0`) still uses the normalized
project reserve and the v85 centre-donor mapping; screen targets from both sources
must dissolve and reassemble together.

`projectChessPreviewHtml()` derives a fixed showcase game from the existing PGN and
renders the recognizable Chess Review board/review layout entirely in `srcdoc`, so
it needs neither Stockfish nor GitHub Pages. `projectWindPreviewHtml()` replaces the
oversized raw upstream map with representative project coordinates, a capacity
filter, Leaflet pan/zoom, and a persistent SVG fallback. External launch/repository
links remain in the slim live-surface bar rather than consuming terrain glyphs.

## v85 - Welcome project focus shares targets with the assembled centre

The Welcome project facet now sits on the camera axis at up to
`main.f * WPF_SCALE` (`1.68`), with an `0.84` docked-FOV/aspect cap; the two
functional side columns slide outward independently. Greeting, figure, calendar,
and completed keyboard-title glyphs are external donor records for the selected
project layout. `configureProjectStage()` omits their target indices and allocates
only the remaining project specs from its 1,836-record reserve. Project close uses
normal handoff into the still-active main Welcome facet, preventing centred
supplemental owners from flying visibly home through the restored identity scene.
Full mechanics and invariants are in `FACET-ASSEMBLY-MANUAL.md` and
`docs/welcome-stop.md`.

## v84: quieter Piano controls and roomier timeline arrows

Piano sets `switchArrows:false`, so its cover no longer lays out the visual
`addUDArrows()` pair. Its two caption rows remain clickable and Up/Down keyboard
switching still works; this is a presentation-only reduction. Other multi-slide
facets retain the shared vertical-switcher artwork.

Work and Education keep their boundary-aware timeline arrows, with the layout gap
increased from 0.90 to 1.25 units. `addTimelineArrows()` still returns the complete
top/bottom bounds and `buildTimelineNavLayout()` still folds those bounds into
`lay.h`, so fit and clearing remain truthful.

## v83: Welcome project selectors assemble an auxiliary scene facet

The v82 screen-space dossier was removed. The five project rows remain ordinary
scrolled Welcome buttons with unique `wproject:<id>` kinds, but only click/Enter
selects the normalized auxiliary `projectStage` facet. Hover/focus is visual only.
That facet is hung on
the main Welcome plane just beyond PORTFOLIO's right edge and is omitted from the
main layout's fit bounds, so existing Welcome content neither shifts nor shrinks.
It is not gaze-fired independently: the row selection assembles it, the main
Welcome look-away releases it, and departure restores its owners normally.

`buildProjectStageLayout()` gives every project the same outer frame, 16:9 screen,
title/body/proof/meta bands, and two-button row. Only the largest variant is
partitioned. `configureProjectStage()` maps those reserved records onto the chosen
variant and restarts their in-flight lifecycle from the records' current world
positions. Switching Chess → Entropy → DocuRAG therefore visibly reorders one
consistent glyph object instead of swapping differently sized cards. Hidden union
records converge on active targets and disappear only on landing.

OPEN PROJECT develops deployed or rebased standalone HTML into `#project-live`.
The 720×405 DOM surface is mapped onto the facet screen with the chess board's
four-corner homography and follows camera drift, zoom, and drag-look as part of the
world. There is no full-screen modal or backdrop. Hover never fetches remote code,
closing the live surface reassembles the screen glyphs, and the music bar is left
untouched. Real-data budget: main Welcome 3,437 + project stage 1,836 = 5,273 of
13,268 glyphs, leaving 7,995 spare.

## v81: gaze-aware timelines and quiet Volunteering

Experience and Education no longer keep their current card and persistent timeline
index assembled when the visitor looks away. Scroll mode now runs the same yaw
hysteresis as every panorama facet: the pair disassembles through `facetOut()` beyond
`F_GAZE_OUT` and reassembles through `facetIn()` inside `F_GAZE_IN`, preserving the
normal terrain flights and handoff rules.

The timeline controls have a larger vertical gap from the first and last rows
(`0.90`, previously `0.42`). `addTimelineArrows()` still returns their true outer
bounds, so the persistent list facet's fit and clearing calculations include the
extra breathing room.

Volunteering is now a static two-entry list. Both roles hold equal emphasis; its
up/down selector, row hit targets, selected-row recolouring, tutor-certificate
DOWNLOAD button, and entry-gating state are absent. Static lists use
`staticList:true`, retain normal facet ownership, and add a slightly larger gap
between entries. The middle-dot separator is transliterated to an ASCII hyphen by
`asciiSafe()`, fixing unsupported-font question marks in both Volunteering and the
BSc Copenhagen/date line.

## v79: timeline arrows above and below the list

Work/Education's optional timeline controls are horizontally centered over the list
instead of hanging from its right edge. The up control now sits completely above the
first row and the down control completely below the last row. `addTimelineArrows()`
returns those outer bounds, and `buildTimelineNavLayout()` includes them in `lay.h`,
so fit and clearing calculations remain truthful for every selectable arrow style.
Boundary hiding, hit dispatch, caret motion, and timeline handoff are unchanged.

## v78: milestone defaults, timeline arrows, and contact polish

Milestone rail is now the factory Work/Education list skin. A new factory-on
**Timeline arrows** control adds vertical versions of the selected rotation-arrow
art to the persistent list facet. At the overview only the down control is live;
after the first step both directions appear, and at the final entry only up remains.
The controls call the existing `timelineStep()` path, so caret motion and handoff are
shared with keyboard navigation. At v78 wheel behavior matched that path; v89 assigns
wheel input to dock zoom instead. Work/Education remain far below the glyph-pool limit.

Contact inputs now keep an opaque black fill both idle and focused; focus no longer
lays a gray tint over the assembled field. The title-to-form gap grew by 0.35 layout
units, giving SAY HELLO a small upward optical lift without changing the form fields.

## v76: unified in-scene details and selectable timeline lists

Every assembled gallery entry with `more` now builds and merges a detail layout, not
only Case studies. Work and Education therefore use the same terrain-owned
cover-to-sections morph, READ LESS return, Escape handling, look-away reset, and
button gating as Cases; their old `#more-card` overlay remains only as a legacy
fallback. In scroll mode both cover and detail layouts receive the same
`shiftLayoutX(3)` before merging, so a detail morph cannot jump back over the
persistent index. Cases keep the exact v75 max-layout merge and glyph claims.

The Experience/Education list retains **Index** as its factory format, with its text
raised from 0.50 to 0.58 and row pitch from 0.96 to 1.08. Journey settings add
**Editorial chapters** (larger titles, small ordinals, dotted separators) and
**Milestone rail** (nodes and a vertical ASCII track). All three return the same
`timelineY` contract and clickable `timeline` buttons, so `timelineTo()`, caret
easing, facet handoff, wheel/keyboard input, and content facets remain unchanged.

On the chess facet, the side mark's rotated top bound is aligned to `imgTop`; “Let's
play a game” and its pawn now begin level with the embedded board instead of hanging
below its top edge.

## v75: assembled case details, reordered studies, revised timelines, restored piano quality

Case-study READ MORE is now an in-scene facet state rather than the `#more-card` DOM
panel. `buildCaseDetailLayout()` builds the Context / Methods / Outcomes composition;
`mergeCaseLayouts()` claims only the larger of the cover and detail item counts, and
`toggleCaseMore()` / `updateCaseMore()` morph the same terrain-owned item records
between those specs. The photo tiles fold while details are active, DOWNLOAD stays
beside READ LESS, READ LESS re-arms the cover develop, Esc returns to the cover, and
look-away resets the facet before its normal home/handoff flight. `more-card` remains
in use for Work/Education role cards. Button hit testing and pulse writes cede while
`moreSwap` owns the glyphs.

The case studies are authored P1→P6 as Plant-Based Meat, Autonomous Transport, VR,
Radiology, Wegovy, and Disciplinary Divide. Their yaws are sequential
`-(i+1)*step`, so rightward rotation follows that order; this is a permutation of the
same six 360/7 slots, not a spacing or cone change. Copy, titles, two-line cover blurbs,
and all detailed sections were revised in the same round. Real `asciiData` /
`ASCII_COVERS` / `BTN_FONT` validation measured 12,959 of 13,268 glyphs with stream
arrows (309 spare); every detailed layout is smaller than its cover.

Work copy now expands the Orange Wheel forecasting, market-intelligence and live-
optimisation sections; Concentrix uses “Technical Advisor & Quality Assurance Analyst”
and the revised knowledge/QA/advisory sections; Nordic Mining's short summary drops the
agency clause. Education leads the university cards with “MSc, Software Design” and
“BSc, Techno-Anthropology”, placing the institution beneath; Gymnasium and Højskole
remain institution-first.

`videos/piano-2.mp4` was restored from the original v67 60 fps encode, undoing v68's
cheap-decode reduction. It now matches piano-1's delivery profile: 1280×720 at 59.94
fps, H.264 High, BT.709 and about 6.1 Mb/s video; the source AAC audio remains copied
bit-exact (184 kb/s for Pathétique).

## v74: shared develop speed, contact optical bounds, and square-by-square chess reveal

The Journey **Image develop speed** setting drives every cover/video/calendar/chess development through `photoStagger()` and `photoTileMs()`; factory 1.5x is the requested 50% speed-up. The chess DOM no longer appears as one opaque layer after its ASCII cover dissolves: a stable shuffled order assigns a delay to each of the 64 `.cb-sq` elements, while player bars and controls follow as chrome. `cbHide()` resets those square transforms so looking away and returning replays the reveal.

Contact marks now trim each authored grid to its visible-ink bounds before row sizing, placement, and hit-rectangle calculation. Discord's padded source cells therefore no longer bias the apparent centre, and all marks share one optically centred row. Education's ITU specialization sets `blurbOneLine`; `buildCoverLayout()` collapses whitespace and shrinks that sentence to the available width instead of wrapping after "big".

Welcome's two side columns are normal facet items with four-row scroll windows. Dynamic row targets preserve `baseTo`, hidden rows cede visibility/hit testing, and the compact rail glyphs remain part of the same assembly rather than a DOM overlay.

## v73: full-view absorption, stable timeline index, and content spacing

The Journey setting **Absorb full field of view** is factory ON. Pass 3 now records every terrain glyph inside the active 80° camera frustum (`viewHalfP`, aspect-derived `viewHalfY`) in addition to the established ellipse/content cone. Full-view and cone records bypass `F_EXTRA_MAX`; OFF is the exact prior corridor behavior. A real-portrait waypoint sample measured 311–11,656 view members of 13,268, so the exemption is required to preserve the no-fade invariant.

Work/Education's left index is one persistent `timelineFacet`, not a copy inside every overview/card. The active content lives in `scrollFacets`; scrolling swaps only that facet while the list stays assembled, and its single caret eases to the new row. `shiftLayoutX()` creates a clean gap between the stable list and content and keeps button/image coordinates plus the declared fit/cone extents aligned. This removes the reported list "assembling twice" during a scroll.

Cover headers now support `sub` plus a smaller/dimmer `meta` line. Work and Education use this to separate role/programme from dates (and Copenhagen on AAU), with more space below stencil titles; Piano receives the same title-to-subtitle breathing room. The Case studies and Beyond the work overview prose is gone. Ikast-Brande and Askov blurbs are gone; ITU now reads "Specializing in Artificial intelligence and big data." Case-study validation against the real covers/font gives 12,956 claimed glyphs with the stream arrows, leaving about 312 of 13,268.

## v72: linear Work/Education timelines and revised copy

Work experience and Education now default to a linear, newest-to-oldest timeline instead of a panorama rotation. Each stop defines an explicit `scrollOrder` whose first entry is the overview; `assembleStop()` follows that order only when `timelineNav==='scroll'`. The clickable compact ASCII index was initially duplicated into each facet in v72; v73 replaced those copies with one persistent `timelineFacet`. Wheel, Up/Down, Left/Right, and clicks call `timelineStep()`/`timelineTo()`; advancing past the final entry continues to the next journey stop, while going above the overview continues to the previous stop. The Journey dev setting **Experience & Education** can switch live to the retained **Rotate panorama** behavior.

All scroll facets share the forward yaw. `updateTimelineMotion()` moves the incoming facet vertically into the same reading position over `TL_MS=900`; the outgoing facet arcs in the matching vertical direction. The receiver is activated before the old facet releases so the existing `facetOut()` handoff remains the glyph arbiter. `baseTo` preserves each item's canonical destination while `scrollMove` supplies only the temporary vertical offset. Do not implement this mode by assigning simultaneous owners or bypassing `hold`/`byMesh`.

This round also shortened the overview prose to "References are available upon request." and "Diplomas are available upon request." The Aalborg University entry now contains only the two-line grade equivalence and has no BSc diploma/download. The diploma PDF was removed from the served project; the Tutor certificate remains on the Volunteering entry. Real-data validation measured Work at 4,646 glyphs and Education at 3,040 of the 13,268-glyph pool.

## v71: welcome side groups assemble normally; greeting types independently

The welcome stop was recomposed into a central greeting → figure → GitHub-calendar → commit-stream spine with ABOUT ME and PORTFOLIO columns on the flanks. Its real navigation labels are ordinary facet items now: the v60/v63 invisible landing plus delayed `updateWelcomeNav` terrain rewrite was removed, so the links share the same `F_IN_MS` assembly as the rest of the facet. `b.nav` remains only for hover/click behavior after `hold`. The default greeting is the explicit welcome-only exception to terrain recruitment: `buildWelcomeTypeSpec` keeps it out of `lay.items`, and `updateWelcomeTitle` reveals newly allocated `'#'` pool proxies one stencil character at a time, then `releaseWelcomeTypeTitle` detaches them. The classic assembled-title option remains. Full layout, lifecycle, and timing details are in `docs/welcome-stop.md`.

Deep reference for the assembled-stop system. **Read FACET-ASSEMBLY-MANUAL.md (repo root) FIRST** for the architecture/validation methodology; this doc holds the accumulated per-version behavior on top of it. Read both before touching facets, covers, stencil buttons, overlay cards, the in-scene video, or stop content.

## Stop info display: assemble mode, facets, covers, buttons, READ MORE (v23-v46)

**Stop info display** (v23, reworked v26–v27 — dev tools > "Stop Info" dropdown): `assemble` (default) or `panel` (the classic HTML overlay + clamped mouse-look, kept intact). In assemble mode a docked stop is a panorama of **facets** (text blocks / ASCII covers) hung at fixed yaws around the camera, **all at eye level** (v37 — anchor z = the camera's own z, pitch 0, so content sits where the scene is and the visitor never cranes); the visitor has free 360° drag-look (`freeYaw`/`freePitch`, street-view drag; scroll still departs, so panel-mode's drag-to-depart doesn't exist here). Each facet fires/releases on **yaw alone** (v37 — horizontal slices: fires within `F_GAZE_IN` ~23° of its compass direction, releases past `F_GAZE_OUT` ~35°; pitch never gates, so looking up or down cannot miss or drop content — with 360/7 ≈ 51.4° gallery spacing the ±23° fire windows can't overlap): its recruits fly staggered quadratic-bezier arcs, swap geometry mid-flight (shared `glyphGeo` cache), and settle as world-anchored content; **every other glyph in that facet's sight corridor is absorbed too** (flies into a random letter, fading only as it lands) — so content reads on pure black, and since v43 **nothing merely fades in place** (fade-in-place survives only as a budget-overflow fallback the raised budget makes unreachable). Partitioning happens once per dock (`assembleStop`): items exclusive per facet (nearest to its anchor, reading-order paired); **every** facet whose patch contains a glyph gets its own absorb record for it (v43 — was: corridor leftovers to the angularly nearest facet only) — gaze changes just replay cached flights, no per-frame searches. **The whole corridor joins the assembly (v40)**: pass 3 records EVERY glyph inside a facet's ellipse — other facets' owned letters included — for absorb flights staggered over the same window as the letter flights (budget `F_EXTRA_MAX` 9000 since v43, raised past the measured worst case ~7.2k members per corridor, validated against the real `asciiData`, so overflow never happens in practice). The near-field gate is `v.dot(F.dir)<0.2` (v43; was 1.2 in v41, 4 before) and each glyph's rim widens with proximity (`×(1+(10−vlen)·0.06)` under 10 units). **The sight cone (v43 — replaces scrapped v42's whole-foreground clearing; `v42.html` was deleted, its number stays burned)**: any glyph nearer than the content plane (`depth<dist+2`) and inside the content block's *exact angular footprint* (`coneY/coneP` = block half-extent + 0.06 rad — catches the rectangle's corners, which the inscribed ellipse missed, and glyphs right at the POV) always gets an absorb record, budget-exempt, on every facet type — nothing sits still or fades between the visitor and the text/image/buttons, while the background beyond the content is untouched (v42's mistake was clearing the whole ±60°/±49° facing view). **Facet-to-facet handoff (v43)**: absorb records are self-clocked (`rec.st`/`rec.mode`, animated in every non-`home` state, so a *holding* facet can still receive) and `m.userData.hold` names the facet currently animating a glyph, arbitrating every conflict. Because the gaze hysteresis makes a neighbor fire *before* the current facet releases, `facetOut` looks each departing glyph up in `stopFacets.byMesh` and, if an active facet has a record for it, launches that record (`launchAbsorb`) instead of the home flight — the old facet's letters fly *straight into* the new content instead of returning home and fading (items flag `handed` so their stale home flight can never resume). `facetIn` conversely steals from an `'out'`-state owner/holder mid-flight, and owners always reclaim their own letters (`facetIn` items clear `hold`). Departure (`disassemble`) passes `noHand=true` so everything genuinely flies home. Handed-off letters morph back to home geometry+color mid-flight; the receiver's landing/restore paths fully restore geometry (`rec.g0`), color and `userData.asm`, so a glyph can bounce A→B→A indefinitely. Ordinary stops have one facet dead ahead (auto-assembles on dock; layout via `buildStopLayout`). **v37 removed the whole facet-height machinery** — the per-direction needed-height (terrain clearance), the ~24° elevation cap and the gallery's shared ring height are gone; every anchor is simply eye level, and the elliptical clearing already guarantees legibility over any terrain. **Arrivals are continuous (v40, sealed v41)**: the flight itself blends the down-gaze up to the horizon over its last 30% (`levelQuat` slerp in the flying branch; the entering branch levels its target outright — assemble mode only, panel mode keeps the raw `poseAt` gaze), and `assembleStop` sets `freePitch=freePitchT=-pitch0` so the docked camera math starts exactly where the flight ended. `frame()` also caps dt at 50 ms: the gallery dock's heavy partition used to inflate one frame's dt and make the old arrival ease consume ~90% of its travel in a single step (the v39 "arrival snap"). v41 removed the last residual cut-over: `dock()` captures the exact touchdown pose (`dockT0`/`dockPos`/`dockQuat`) and the docked branch eases from it into its own pose math over 1.6 s (`dr` lerp/slerp) — so the flight's damped-follow lag, the `lookTX/lookTY` mouse sway and the idle breathing drift all fade in instead of switching on at full amplitude at flight end. (A dev-tools re-assemble while already docked sees `dr`=1, i.e. no blend.) The **clearing is elliptical, not rectangular** (v27): each facet fades/absorbs every glyph inside a jittered angular ellipse (`Ry/Rp` = block half-extent + 0.15 rad, per-glyph rim jitter + per-glyph fade rates via `fades[].k`), patches may overlap between facets (v43: every overlapping facet keeps its own absorb record; `userData.hold` decides who animates). Fade speed was retuned in v39 (`F_FADE_MS` 420→260, `k` floor 0.5→0.9) — the slowest glyphs used to linger visibly after the text had assembled. A stop with a `gallery:` array (the **Case studies** stop, waypoint xf-0.34/yf0.22) adds 6 ASCII covers ringing the visitor at **even 360/7 spacing** (earlier ±170° spread put buses/food only 20° apart), all level at eye height like every other facet (v37; the old shared max-zNeed ring is gone). `ASCII_COVERS` (~11KB) is generated **offline** by `gen_covers.py` (34-col grids, ramp `' .:-=+*#%@'`, bright paper covers auto-inverted so ink glows, cells colored by luminance via `setImgColor`). **v36 full-frame fill**: the three white-background covers (`vrchat`, `radiology`, `wegovy`) were regenerated so the *whole* frame is ASCII, not just the subject — earlier they mapped the white paper to spaces (empty), so the cover was subject-shaped and the develop into a rectangular photo looked wrong. The regen (from `images/*.png`, box-downsampled to the same cols×rows, inverted `val=1−L`, ramp index = `1 + round(val·8)` so the floor is `.` never space) fills the background with a faint dotted field while the darker subject still reads as denser/brighter glyphs. Same cols/rows/cw/ch, so layout is unchanged; the other covers (`networks`/`buses`/`food`/`buses_art`, already ~90–99% filled) were left byte-identical. Filling these three raises the gallery from ~5.3k to ~8k of the 13,268 glyphs — still well under the single-partition budget (`assembleStop` pass 2 claims all 7 facets at once from the shared pool). No standalone `gen_covers.py` in the repo; regenerate inline from `images/` if the source covers change. **The develop** (v27): ~0.45s after a cover finishes assembling (`PHOTO_DELAY`), the real front page fades in as an 8-column grid of textured tiles (`buildPhotoTiles`, staggered `PHOTO_STAGGER/TILE_MS`, placed 0.35 behind the glyph plane) while the image glyphs dissolve; the title stays as glyphs; looking away folds the photo up fast and everything scatters home (repeatable). Textures come from `COVER_PHOTOS` — **data-URI JPEGs (512px, ~320KB total, generated offline by `gen_photos.py`)**, because external image files would taint WebGL under file://. The bus cover (`ascii:'buses_art'`) assembles from the pre-made ascii-art variant before developing. Regenerate both embedded blocks after swapping cover images. **Cover layout & buttons (v37, reworked v39–v40)**: each gallery entry carries `tags`/`sub`/`blurb`/`pdf`/`more` alongside `img`/`title`. `buildCoverLayout` stacks (top→bottom): title (**always one line** — long titles auto-shrink from s 0.95 to fit ~23 units instead of wrapping) → subtitle (s 0.55) → the ASCII cover grid → blurb (s 0.55, wrap 48) → the button row. Tags do NOT appear on the cover (v40) — they render as chips in the READ MORE card only. Cover `hFit` is 1.25 (the fit math uses `BASE_FOV` 52 but the docked FOV is 80, so >1 is real headroom; this keeps the developed image at its v38 size, f=1.0 for all six covers). **Glyph budget is TIGHT (v41)**: the 5×7 stencils put the gallery at ~12.6k items + ~300 intro ≈ 12.9k of the 13,268 pool (~400 spare). Adding text to any cover (longer blurb/title/sub) can overflow the pool, which silently shorts the LAST-claimed cover (food) — validate with a quick Python count against `ASCII_COVERS` before shipping content edits. **Buttons are ASCII stencils (v40, refined v41)**: solid blocks of white `'#'` glyphs with the label (DOWNLOAD / READ MORE) punched out as holes, so the black letters are the background showing through — built from `BTN_FONT` (5×7 bitmap caps since v41, only the letters those labels need) on a `BTN_CELL` 0.19 grid, 1-cell padding, glyph scale cell×1.15 (any larger and the fill bleeds into the 1-cell hole strokes and swallows the letters — that killed the first v41 attempt at cell×1.5). Button items are flagged `btn:'pdf'|'more'` and `L:null` (they assemble from glyphs like all text and survive the photo develop); each button records a padded layout-space hit rect in `lay.btns`, which the facet copies (`F.btns`, each `{kind,cx,cy,hw,hh,items,hover}`; items collected in partition pass 2). `updateFacet` pulses settled button glyphs gray→white (`BTN_DIM` #a8a8a8 → `BTN_HOT` #fff, hover pins bright + pointer cursor; skipped when inverted), and the download button does one scale "pop" (`BTN_POP_DELAY` 1.5s after hold, `BTN_POP_MS` 450, ×1.3 sine — reads as a bold flash on the solid block) — scale writes only in 'hold' so flights are never fought. Clicking = a `pointerup` within 6 px of its `pointerdown`; `facetButtonHit` intersects the pointer ray with the facet plane and tests each rect: 'pdf' → `downloadPDF` (v43: `window.open(_blank)` — the report opens in its own tab instead of hijacking the site's tab; the READ MORE card's download link is `target="_blank"` too), 'more' → `showMore(F.g)` opens **the READ MORE card** (`#more-card`, an HTML side panel styled like `#panel`, left-center, z 7) with the project's Context/Methods/Outcomes (per-entry `more:{context,methods,outcomes}`, all English) plus a download link. The card closes on ×, Esc (checked before Esc-to-free-roam), the cover releasing (`facetOut` of any `F.g` facet), or `disassemble`; while open, the window `wheel` handler early-outs so reading can't charge a departure (the card itself stops wheel propagation and scrolls natively). (v59 removed the stop's bottom-left mini dock; the PDFs are reachable through the covers' DOWNLOAD buttons alone.) Budget: gallery needs ~5.3k of the 13,268 glyphs. `disassemble(true)` instant-restores everything (called from `beginIntro`, `genRun`, `assembleStop`); departure animates facets home via the `asmRetired` list. **The bottom-left mini dock is gone (v59, user request)**: in assemble mode `showStop` never shows the HTML panel at all (`#panel.mini` CSS remains but is never `.in`); stop `media:`/`links:` now surface only in the classic panel mode. Media images and PDFs live in `images/` and `pdfs/` (from the old `portfolio-main` site, which also supplied the stop content). The journey is now **6 stops** (v57: welcome, **Work experience**, **Education**, case studies, **Interests**, contact) — every retired stop's waypoint (incl. the old Orange Wheel stop, folded into Work experience) remains a plain path point, so the flight path is unchanged.

## v57: every stop is a facet gallery

**v57 — every stop is a facet gallery now.** The Case-studies machinery was generalized and rolled out to the rest of the journey; `gen_assets.py` methodology (scratchpad, offline) produced all new `ASCII_COVERS`/`COVER_PHOTOS` entries. What changed in the shared code, all in `buildCoverLayout`/`assembleStop`/`showMore`: gallery entries may omit `img` (**text-only facets** — bigger one-line title cap 1.30, no grid, no develop, `dist` ASM_DIST); `btns:[{t,kind,data}]` adds **custom stencil buttons** beside DOWNLOAD/READ MORE (BTN_FONT gained G I P S V Y); `href` makes a cover a **hyperlink mark** (no develop, `cap` caption line pulses as the affordance, one big kind-'link' hit rect over grid+caption); gallery ring spacing is now `360/(n+1)` with alternating ±1,±2,… placement (still max 6 gallery facets — spacing must exceed 2×F_GAZE_IN); `photoKey` is only set when `COVER_PHOTOS` actually has the key; `more.sections:[[h,t],…]` renders custom card headings (the classic context/methods/outcomes trio still works), plus `pdfLabel` and `link` ("Visit the website") on the card. Button dispatch (pointerup) gained kinds `chess` / `video` / `form` / `link` (mailto via location.href, else window.open _blank). The stops: **Work experience** (6 landscape logo "cards" — OW, Nordic Mining, Concentrix, Introtech, UNICEF, Artium+Brande Åbo combined — ASCII-impressionistic until the develop reveals the crisp logo; OW/Nordic/Concentrix carry READ MORE cards), **Education** (4 text-only facets; BSc diploma + tutor certificate are real DOWNLOAD buttons — those two PDFs were un-gitignored in v57 because the site serves them now), **Interests** (chess board cover + two piano-still covers; VIEW GAMES opened `#chess-card` — a full PGN replayer with a real legality engine (`cvMoves`/`cvSan`, SAN disambiguation needs legal-move filtering) stepping via buttons/arrows/wheel — *the card AND the engine were deleted in v65: the games are chess.com embed iframes hung in the scene now, see the v65 section*; the two piano recordings — `videos/piano-1.mp4`/`piano-2.mp4`, 720p30 H.264 re-encodes of the iPhone HLG originals — merged in v61 into ONE facet that plays them IN-SCENE on a video plane; the `#video-card` overlay is gone — see the v61 paragraph), **Contact** (redesigned in v59 to ONE flipped facet — see the dedicated paragraph below; the octocat/LinkedIn marks are rasterized offline from the official SVG paths, subject-shaped, whole mark is the link; MESSAGE opens `#contact-card`, a fetch-POSTed Formspree form, endpoint `mbdlvnjo` from the old site; failure text points at plain email). The overlay cards (chess + contact since v61) shared the `.ovl-card` skin, closed on ×/Esc/`disassemble` and held the wheel via `ovlOpen()` — *all gone as of v65: the contact card became the embedded form (v64) and the chess card became the in-scene embed (v65); `.ovl-card` CSS, `ovlOpen` and `hideOverlays` are deleted*. Glyph budgets validated against the real `asciiData` (scratchpad `validate.py`, replicates the layout counting + parses JOURNEY via esprima AST; re-run after v61's stencil titles/arrows): work ≈7.0k, interests ≈2.8k, edu ≈3.1k, contact ≈1.5k — case studies (≈12,965, ~300 spare) remains the binding worst case.

## v61: stencil typography, in-scene video, rotation arrows

**v61 — stencil typography, in-scene video, rotation arrows.** Four coupled changes. (1) **Typography**: `BTN_FONT` grew to the full A–Z, digits 0–9 and `. , ' - & ? ! : ( ) /`, with helpers `stGlyph`/`stCols`/`stFill` (metrics/fill counts) and `layStencilLine(items,t,cell,x0,yTop,extra)` (lays one line of positive `'#'`-cell stencil letters; `extra` merges btn/nav/wd metadata). **Every facet title now renders in this stencil face** (uppercased, cell shrinks to fit): `buildStopLayout` (cell ≤0.27), `buildCoverLayout` (≤0.16 with a grid, ≤0.20 text-only), `buildContactLayout` (0.20) and the welcome title "HI, I'M THOMAS." (0.20). **Exception: case-study cover titles stay plain one-liners** (`buildCoverLayout(g,plainTitle)`, passed as `st.id==='cases'`) — at ~16 glyphs/char the six long Danish paper titles would add ~3k items and blow the 13,268 pool, and the cells would be unreadably small. Body text got tighter: `ASM_ADV` 0.78→0.68. (2) **Welcome**: the "SECTIONS" header is gone (labels are their own affordance; nav waves renumbered 0-based, list rides 0.5u above centre on the figure), and the commit banner is now a **stencil stream**: `startBannerWrite` lays the message in `BTN_FONT` cells (cell ≤0.15, shrinks to the calendar width) and each cell self-clocks off its stencil column — assemble at `col·WB_COL` (22ms), linger `WB_LINGER` (3400ms — deliberately longer than the longest message's sweep so every stat is briefly readable whole), then stream home; the head of a message dissolves while its tail is still arriving, one continuous character stream (`phase 'stream'` replaced write/hold/clear). The banner reserve is sized from the actual messages (`max(stFill)+8` ≈ 300–450 glyphs, was a fixed 30) — fine at welcome's ~2.4k usage. (3) **In-scene video** (the Interests stop): the two piano entries merged into ONE facet with `vids:[{src,ascii},…]` + `imgScale:1.6` (the still — and thus the video — renders 1.6× a standard cover; grid pitch scaling in `buildCoverLayout`). The `#video-card` overlay is deleted; `PLAY` (`kind:'vplay'` → `facetPlayVideo`) builds a **world-anchored video plane** (`buildVideoPlane`, THREE.VideoTexture, 0.35 behind the glyph plane, exactly the grid area, stationary like the photo tiles), starts the video immediately, dissolves the ASCII cells under it and pauses the music bar (`musicHold`/`musicRelease` via `#m-play`, mirroring the old overlay's truthful-state trick); PLAY again toggles pause; video end rests on the last frame (no fold — that would be a fade-in-place to undo); look-away (`facetOut`) folds the plane and pauses; `disposeFacetTiles` also disposes the plane. Under `file://` (tainted WebGL) vplay falls back to `window.open` of the raw file. The **next-arrow** (`VNEXT_ART` chevron right of the grid, `kind:'vnext'` → `facetNextVideo`) folds any playing video, advances `vIdx`, rewrites `it.geoA/it.L` from the next `ascii` grid (both piano grids are 34×16, fully filled — 1:1 cell mapping via `it.gr`, threaded through pass 2) and launches self-clocked morph flights (`F.vSwap`, animated in `updateFacetVideo`, swept L→R by column): cells that were developed away WRITE in from their terrain homes, visible cells do an out-and-back arc morphing at the apex. `renderDirty` is forced every frame the plane is visible (a playing video must never hold the last render). (4) **Rotation-hint arrows**: on every multi-facet stop (`defs.length>1` — welcome/contact are single-facet and skip by the same rule) each facet is flanked by a mirrored pair of ramp-shaded ASCII arrows (`ROT_ARROWS`, three designs: `stream`/`wedge`/`dart`, dev panel ▸ Journey ▸ "Rotation arrows", `arrowSelect` in CTRL_DEF, default `stream`, `'off'` available; `layArrowArt` lays them like the gh/li marks — luminance-shaded cells; `addFlankArrows` appends them to a finished layout and grows `lay.w` so the clearing ellipse covers them). Clicking one (`kind:'rotl'/'rotr'` → `rotateDock(±1)`) turns `freeYawT` a whole facet step (+1 = left, matching the yaw math). **Case-studies covers skip the arrows** (intro facet only): that stop runs ~12,965 of 13,268 with the stencil stop-title included (~300 spare — revalidate in Python before adding ANY content there). *(Superseded in v62: the covers now carry a COMPACT pair — see the v62 section.)* Arrow/vnext button cells keep their luminance shading in the pulse loop (`isArt` branch — base shade + gentle glow, hover lifts toward white) instead of the flattening gray→white stencil-button pulse.

## v62: compact rotation arrows on the case-study covers

**v62 — the case-study covers get rotation arrows after all (user report: "no turn arrows after the intro").** v61 had skipped them because six full pairs overflow the pool (stream: 12,965 base + 6×54 = 13,289 > 13,268 — the overflow would silently short the last-claimed cover, food). The fix is `ROT_ARROWS_SM`: compact variants of the same three designs (stream 5×9 / 15 cells per arrow, wedge 5×4 / 12, dart 3×7 / 9 — all half-ish the full art's cells, same `COVER_RAMP` chars, every char left-right symmetric so `layArrowArt`'s mirror stays a pure column reverse). `assembleStop` now flanks EVERY facet of a multi-facet stop: full art everywhere, compact art only where `st.id==='cases'&&d.g` (the six covers; the cases intro facet keeps the full pair). Validated in Python against the real data (scratchpad `validate_cases.py`, replicates buildStopLayout/buildCoverLayout/layBtnRow counting; the no-arrow cases base is 12,911 in all three style runs — cross-check): worst case is stream at **13,145 of 13,268 (~123 spare)**; wedge 13,105, dart 13,051. **The cases margin is now ~123, not ~300** — revalidate before ANY content edit there. `addFlankArrows` still grows `lay.w` by the pair, so cover facets fit-scale fractionally smaller than in v61 — same behavior the work-stop covers always had.

## v64: embedded contact form, real chess games, chess.com/discord marks

**v64 — the contact form moved INTO the scene, the chess games became real, and two new marks landed.** (1) **Contact** (see the updated contact paragraph below): the `#contact-card` overlay is GONE (CSS + JS deleted; `ovlOpen()` briefly survived as just `chessOpen` until v65 removed it entirely). `buildContactLayout` assembles the whole form as glyph chrome — field frames ('+' corners, '-' top/bottom edges, ':' sides, dim `L:0.24`), bright small labels (NAME / EMAIL side by side, SUBJECT, MESSAGE), a SEND stencil button via `layBtnRow` (new button kind `'send'` → `cformSubmit()`), and a status line — and records each input's layout rect in `lay.fields` (id `cf-name`/`cf-email`/`cf-subject`/`cf-msg`/`cf-note`), copied to `F.fields`. `#cfields` (z 4) holds transparent HTML inputs; `updateContactForm()` — called in `frame()` right after `updateAssembly`, when the camera pose/FOV are final — projects each rect to screen px every frame (it refreshes `camera.matrixWorldInverse` itself since render hasn't run yet), so the inputs ride the breathing drift and drag-look exactly like the glyphs. The overlay fades in (`.on`) only when the facet reaches `'hold'` and hides (+blurs) whenever the stop/facet/state stops matching, so look-away and departure just work; typed values persist across visits. Esc inside a field only blurs (wrap-level keydown with stopPropagation); Enter in a single-line input submits; wheel over the fields stops propagation. Submit still fetch-POSTs Formspree `mbdlvnjo` — **the failure text no longer exposes the email address** (it points at the LinkedIn mark). NOTE: the endpoint currently 403s ALL AJAX ("reCAPTCHA must be disabled … to submit via AJAX") — the fix is a Formspree dashboard toggle, not code. The EMAIL button and the panel-mode mailto link are gone (the address never appears anywhere); the body text was removed (title + form + marks only). Marks shrank (`CONTACT_MARK_S` 0.55→0.40) and gained **discord** (new `ASCII_COVERS` entry, rasterized from the brand SVG via svglib+rlPyCairo, same 30-col pitch as gh/li): a mark with `copy:` instead of `href:` gets a `kind:'copy'` hit rect — clicking copies the username to the clipboard and `flashHint`s "Discord: Julsgaard — copied". Contact `hFit` 0.80→0.92 (the form needs the size). (2) **Chess**: `CHESS_GAMES` now holds Thomas's three real bullet wins (vs Nixkram 2516, kratoscollection 2324, DonquixotDoflamingo 2202 — from `api.chess.com/pub/player/julsgaard/games/YYYY/MM`), movetext kept WITH the `{[%clk …]}` comments driving player bars + live clocks in the card. *(Superseded in v65: the card, the SAN engine and the PGN data are deleted — `CHESS_GAMES` shrank to `{emb, link}` per game and the boards are chess.com's own embeds hung in the scene; see the v65 section.)* (3) The chess **gallery entry** carries `mark:{img:'chessdotcom',href,cap:"Let's play a game :)"}` — generic `buildCoverLayout` support: after the button row, a small shaded mark (s 0.34) + pulsing caption beside it, one `kind:'link'` rect over both (mark cells unflagged so shading survives the pulse loop; same pattern as the contact marks). Budgets: contact ≈2.6k, interests ≈3.2k — nowhere near the pool; the cases path is byte-identical (no `mark` there, `plainTitle` unchanged).

## v65: the chess games moved INTO the scene (chess.com embeds) — SUPERSEDED by v66

**v65 — the chess board became chess.com's own, hung in the scene.** The `#chess-card` overlay, its `.ovl-card` skin, the whole home-grown PGN/SAN legality engine (`cvMoves`/`cvSan`/`cvApply`/…, ~200 lines) and the embedded PGN movetext are DELETED; `ovlOpen()`/`hideOverlays()` and the card's Esc/arrow-key handling went with them. In their place, the **contact-form projection trick applied to an iframe**: `CHESS_GAMES` (declared just above `JOURNEY` — "EDIT YOUR CHESS GAMES HERE" banner) is now `{emb, link}` per game, where `emb` is a chess.com embed id (Share ▸ Embed on any game → `chess.com/emboard?id=…`). The chess gallery entry carries `games:CHESS_GAMES` plus three compact stencil digit buttons (`kind:'cgame'`, `data:0/1/2`, new per-entry `btnCell:0.26` — `layBtnRow` grew an optional cell param) under a `blurb` caption ("pick one:"); clicking one calls `facetChessGame` → `updateChessBoard()` (called in `frame()` right after `updateContactForm`, camera final) projects the cover-grid rect to screen px every frame and positions `#cboard` (z 4) there — one lazily-created iframe per game (kept, so switching back is instant), `transform:scale()` from a fixed internal width `CB_W` 430 (their narrow one-column layout: fixed ~360 px board + step controls; the wide layout drops the controls — never go wide), so the real chess.com UI (green board, their pieces, players/result header, first/prev/next/last) rides the breathing drift and drag-look like the glyphs. **The iframe IS the crop window** (`scrolling=no`, height = `natH−CB_CROP` where natH comes from their `{id, frameHeight}` postMessage, default 612): the move list + "Play Chess" footer are clipped inside the iframe's own viewport. **Never let the iframe overhang the wrap** — a cross-origin iframe composites as its own layer and, at least under headless/SwiftShader, the overhang blacks out the canvas beneath it (that invisibly ate the GAME buttons + caption during v65 development; real-browser GPU compositing didn't show it, but don't rely on that). While a board is up, the facet's photo develop folds under it (`updateFacet`'s photoKey gate is `holding && !F.cbOn`; the fold branch also sets `renderDirty` — in 'hold' nothing else keeps frames coming); look-away (`facetOut`) and `restoreFacet` clear `cbOn`, so leaving closes the board and coming back re-develops the cover photo and wants a fresh GAME click — the embed is state-gated in `updateChessBoard` (journey + docked + assemble + `state==='hold'`), so Esc-to-free-roam/departure just work. Under `file://` the emboard never boots (chess.com refuses, like YouTube) — `facetChessGame` falls back to `window.open(link)` exactly like the piano video. The facet itself got the size the board deserves: `imgScale:1.95` and a new per-entry `hFit:1.5` (threaded through `assembleStop`'s defs; 1.25 remains the cover default — the real BASE_FOV→80 headroom is ~1.72, so 1.5 is still safe), `sub` dropped. Budgets: interests ≈3.5k of 13,268 (chess facet ≈1.8k) — nowhere near the pool; cases untouched. **Verification note (bit us):** Chrome's heuristic cache served a STALE `index.html` over localhost during headless testing — cache-bust (`?ts=`) or `Network.setCacheDisabled` before trusting a headless run; and the buttons-eaten-by-black bug reproduces ONLY under headless software compositing, so judge DOM-over-canvas layering in a real browser.

## v66: our own chess.com-style board (ratings + clocks), auto-develop for chess & piano

**v66 — the emboard iframes are gone; the board is ours again, and both Interests covers auto-develop.** Why: the user needed player names+ratings and the per-move bullet clocks, and the chess.com embed can show neither AND can't be driven from outside — its bundles were inspected (headless): the only outbound message is `{id,frameHeight}`, there is NO command listener, so cross-origin the current ply is unknowable (its own document-level ←/→ keyboard nav works, but only with iframe focus, which still leaves clocks unsyncable). So the v64 PGN/SAN legality engine (`cvStart/cvAttacked/cvApply/cvMoves/cvSan/cvTokens`, restored verbatim from commit 8f185e6) drives a **DOM board styled exactly like chess.com's viewer**: their green theme (#ebecd0/#739552), their neo piece art hot-linked from `images.chesscomfiles.com/chess-themes/pieces/neo/150/` (per-square diff so unmoved pieces never re-render; `onerror` swaps in unicode pieces when the CDN is unreachable), inside coordinates, last-move highlight `rgba(255,255,51,.5)` — plus name+rating bars above/below the board (Thomas's side at the bottom via `me:'w'|'b'`, chess.com-style clock chips right: white chip light, black chip dark, side-to-move carries `.on`), per-move clocks parsed from the `{[%clk …]}` comments (`cvClkAt`: remaining time after that side's latest move; base 60 at ply 0), and a mono `|« ‹ n/N › »|` control row (the only pointer-events:auto part — drag-look works over the board). `CHESS_GAMES` = `{w,wr,b,br,base,me,link,pgn}` with the movetext from `api.chess.com/pub/player/julsgaard/games/YYYY/MM` (KEEP the %clk comments). **Positioning/jitter**: the whole 360×462 internal-px stack is placed by `updateChessBoard()` as ONE composited transform (`translate3d(...) scale(s)`, `transform-origin:top left`, `will-change:transform`) — zero per-frame layout; the v65 iframe re-wrote left/top/width/height every frame and visibly shimmered. **Auto-develop**: the chess facet has NO photoKey (`!g.games` guard in `assembleStop`; the old `chessboard` COVER_PHOTOS entry is now unused) — instead `updateChessBoard` schedules `facetChessGame(F, max(0,cbIdx))` PHOTO_DELAY after `'hold'` (`F.cbT0`), and `facetChessGame` one-shot dissolves the cover's `dev` cells (`F.cbDis` + per-item `pD`, animated in `updateFacet` with a renderDirty window — in 'hold' nothing else keeps frames coming). Look-away clears `cbOn/cbT0/cbDis`, so a return re-develops (same game, same ply — `cvLoad` is skipped when `cv.gi` already matches). **←/→ step moves while the board is up**: the journey keydown defers via `chessBoardActive()` (↑/↓/PageUp/Down/space still travel; Esc still exits). Digit stencil buttons still switch games (`kind:'cgame'`). Works under `file://` (no iframe to refuse; only the piece PNGs need the network). **Piano auto-develop (same round)**: `assembleStop`'s photoKey now allows vids facets — key = `vids[0].ascii` (COVER_PHOTOS has had `piano1`/`piano2` stills all along) — so the still develops into the real first frame on arrival, like every photo cover; the photo gate grew `&&!F.vOn&&!F.vSwap` (a playing video or a mid-swap folds the photo), and `facetNextVideo` repoints `F.photoKey` at the new recording's still and flags `F.pKill` — the fold branch disposes the old tiles once invisible and re-arms `pT0/pOn/pDone`, so the NEW still develops after the character swap settles. `tourDwell`'s develop beat now also covers `F.games`. Headless-verified end-to-end: dock → rotate → cover assembles → board auto-develops (bars/clocks correct vs the PGN trail), 6×→ steps + clocks match %clk exactly, game 3 unflips (Julsgaard white at bottom), piano develops piano1 → vnext develops piano2 → PLAY runs the video plane, Esc restores the portrait clean.

## v67: piano captions + bigger video, skip-track mark, chess board pinned in perspective

**v67 — the piano facet got a tracklist, a media-idiom next control, and the chess board stopped swimming.** (1) **Piano content**: `sub` is now "Current practice repertoire", the blurb is GONE, and each `vids` entry carries `cap:` (Moonlight / Pathétique third movements — asciiSafe maps é→e). `buildCoverLayout` lays every `cap` as its own single line under the still (s ≤ 0.5, shrinks to the grid width, flagged `vcap:<idx>`, threaded through partition pass 2 like `gr`); `updateFacetVideo` recolors settled caption glyphs every frame in 'in'/'hold' (skipped when inverted): the CURRENT recording's line eases to `VCAP_HOT` white, the other to `VCAP_DIM` #5f5f5f — so the pair reads as a mini tracklist and doubles as the "there are two recordings" affordance, and `facetNextVideo` needs no caption machinery at all (the highlight crossfades by itself, `renderDirty` only while lerping). Dropping the 3-line blurb + `imgScale` 1.6→2.1 (hFit 1.4) renders the still/video noticeably bigger. (2) **`VNEXT_ART` redesign (user report: it looked like the rotation arrows)**: the fading-chevron mini-stream is replaced by a 7×8 skip-track mark — solid shaded triangle + full-height `@` bar, the ⏭ media idiom — cell 0.30→0.26, yTop generalized to `imgCY0+rows/2*cell`. Same `btn:'vnext'` flag, so the isArt shading branch and hit dispatch are untouched. (3) **The videos themselves are 60 fps now**: `videos/piano-1/2.mp4` re-encoded from the Desktop originals (1080p60 HEVC 10-bit HLG) — 1280×720@59.94, x264 CRF 20 capped 6 Mbps (CRF 18 uncapped hit 110 MB — over GitHub's 100 MB limit; the iPhone grain eats bitrate), HLG→SDR via `zscale linear npl=100 → tonemap hable → bt709` (frame-compared vs the old 30 fps encode — match), **audio stream COPIED bit-exact** from the originals (177/184 kb/s AAC, "as good as possible" per user). imageio_ffmpeg's binary has zscale/tonemap/libx264. (4) **Chess board pinned (user report: it "moved with the view" under drag-look)**: `updateChessBoard` no longer emits translate3d+scale (which kept the DOM stack screen-facing — only its position tracked the glyphs, so any off-axis gaze made it swim against the scene). It now uniform-fits the CB_W×CB_H stack into the cover-grid rect in WORLD units, projects the four corners, and maps the box onto that quad with ONE `matrix3d` homography (`cbQuadTransform`, classic Heckbert square→quad; `transform-origin:top left` unchanged; returns null → `cbHide()` on degenerate/NaN). The board now leans/foreshortens exactly with the facet plane; the control row stays clickable through the projective transform (CSS hit-testing handles matrix3d — verified headless: step clicks advance the ply). Headless-verified end-to-end: captions bright/dim swap on the skip mark, piano2 still develops, PLAY runs the plane (music bar held), chess board auto-develops and stays glued to the glyphs under ± drag-look. Budgets: interests ≈3.6k of 13,268 (captions ~130 glyphs, blurb −140) — nowhere near the pool; the cases path is byte-identical.

## v68: arrow keys work the stop, tracklists are clickable, slide covers, highlight lists, tilted chess.com mark

**v68 — stop-local arrow keys, clickable tracklists, the Earlier-roles slide card, the Volunteering highlight list, and the chess.com mark tilted beside the board.** One coupled round; all validated against the real `asciiData` (budget counter in this session's scratchpad — work ≈6.3k, interests ≈3.6k, edu ≈2.4k of 13,268; the cases path is byte-identical, ~13.1k / ~130 spare unchanged).

1. **Arrow keys (journey keydown)**: in assemble mode the arrows no longer travel the rail — **←/→ call `rotateDock(±1)`** (one facet step; nothing at single-facet stops — welcome/contact), and **↑/↓ drive the faced facet's vertical switcher** via `facedSwitchFacet()` (a facet in `'in'`/`'hold'` with multi-`vids` or an `elist`; `'hold'` outranks a still-assembling neighbor). `chessBoardActive()` still owns ←/→ for the moves while the board is up. **Travel is now space / PageDown / PageUp** (plus scroll-in-panel-mode, rail, welcome section list); panel mode keeps the old arrow-travel.
2. **Clickable tracklists**: every caption group lays a rect-only button per line (no `btn` flag on the glyphs, so pulse never fights the tracklist colors): `vsel` (piano/slide captions → `facetGoVideo(F,data)`), `gsel` (the chess **match list** that replaced the digit GAME buttons — `CHESS_GAMES[i].cap` lines under the board → `facetChessGame`), `esel` (highlight-list entries → `F.eIdx=data`). Current line eases to `VCAP_HOT`, hover lifts to `VCAP_MID` (#b4b4b4), rest `VCAP_DIM`; chess/list recoloring lives in `updateFacet` (games/elist blocks), piano's stays in `updateFacetVideo`. The chess current index is `max(0,F.cbIdx)` so the list is truthful before the first develop.
3. **Slide covers**: `vids` entries **without `src`** are pure slides — the Earlier-roles card (`vids:[unicef,artium,brande]`, chronological captions) cycles logos through the same morph machinery (`facetGoVideo` is the generalized core; `facetNextVideo`/`facetStepVideo(F,±1)` wrap it). Layout swaps the skip-track mark for **`UD_ARROW`** (a transpose of the compact 'stream' rotation chevron; `addUDArrows` lays the mirrored up/down pair right of the grid, kinds `vprev`/`vnext`) — a `vids` facet with real recordings (piano) keeps the skip mark. Slide grids MUST share dims for the 1:1 `gr` mapping (all work cards are 34×15). New `ASCII_COVERS`/`COVER_PHOTOS` entries `artium`/`brande` were generated from `images/` — **logo composited on a BLACK 512×265 card** (the work-cover convention; the first attempt on white developed as a glaring white box), ascii ramp WITHOUT invert (bright ink on dark card); the unused combined `earlier` entry was deleted from both blobs.
4. **Highlight lists** (`list:[{h,d},…]` on a gallery entry — the Volunteering facet, moved here from Education with its tutor-certificate DOWNLOAD): every entry's header+detail lines assemble flagged `en`/`eh`; `F.elist`/`F.eIdx` pick the bright one (headers `VCAP_HOT`/`VCAP_DIM`, details `LIST_BODY` #d2d2d2 / `LIST_DIM2` #464646); `addUDArrows` pair (kinds `eprev`/`enext`) + `facetStepEntry` cycle it. Nothing moves — it's pure recolor, so no budget/flight risk.
5. **`mark.side` + `mark.tilt`** (the chess.com pawn): the mark block (pawn + wrapped `cap` + new `cap2` "chess.com ->" line, all `btn:'link'`-pulsing except the shaded pawn cells) lays out locally centred, is rotated by `tilt` (−0.16 rad; glyphs stay upright — the tilted baseline reads as the tilt) and hangs at `bdW/2+0.6` right of the **projected board's** real width (`bdW=min(iw/CB_W,ih/CB_H)*CB_W` — the DOM board is narrower than the grid, so the mark tucks into the margin and the facet barely widens). One rotated-extent 'link' rect covers it.
6. **Work stop is chronological** (user: right = most recent, left = oldest): with the `-1,+1,-2,+2,…` ring placement, array order `[OW, Earlier, Nordic, Concentrix, Introtech]` walks the ring clockwise OW → Nordic → Introtech → Concentrix → Earlier. UNICEF's own facet is gone (folded into Earlier roles), all cover blurbs moved into the READ MORE cards as an 'In short' first section (Introtech gained a card for it). Education is 3 facets now.
7. **Chess board chrome**: `.cb-bar` 34→38 px, `.nm`/`.ck` 15→17 px, `CB_H` 462→**470** (user: bigger names/ratings/clocks).
8. **piano-2.mp4 re-encoded for cheap decode** (user report: 60 fps piano-2 stuttered/desynced on their PC while piano-1 kept up; both had IDENTICAL x264 settings at ~6.1 Mbps — the Pathétique content is simply heavier): still 1280×720@59.94 from the Desktop HLG original (same zscale→hable→bt709 chain), but `-tune fastdecode` (no CABAC, no deblock, no weightp) + `ref=2` + CRF 19 capped 4.5 Mbps → 4.6 Mbps, ~35-40% cheaper software decode. Audio still copied bit-exact. piano-1 (which played fine) was left untouched.

Headless-verified end-to-end (CDP screenshots): ←/→ rotate at Experience (OW right of intro, Earlier roles left), ↓ swaps UNICEF→Artium (logo develops, caption highlight follows), chess board auto-develops with the match list + tilted mark, ←/→ step plies while it's up (4/104), a match-list click loads game 2 (bar renames), piano caption click switches tracks, Volunteering highlight cycles on ↓.

## v69: subject-shaped logo covers, education logo cards + ITU MSc, gated DOWNLOAD, one arrow idiom, English case titles

**v69 — subject-shaped covers, the education stop becomes four logo cards, and a batch of user content fixes.** All validated against the real `asciiData` (scratchpad `budget.py` — an esprima-AST counter that parses JOURNEY/ASCII_COVERS/BTN_FONT straight from the file: work ≈4.6k, edu ≈3.4k, interests ≈3.3k, **cases ≈13,121 / ~147 spare** — the shorter English titles *improved* the binding margin). Headless-CDP verified end-to-end (two drives, 23 screenshots).

1. **Subject-shaped ASCII covers (user report: "the ASCII that first loads is a square")**: every logo cover (`ow`/`nordic`/`concentrix`/`introtech`/`unicef`/`artium`/`brande`) was regenerated with background cells as SPACES instead of the old full-frame `.` floor — only the logo itself renders, the black card never shows as a faint dotted rectangle. Regenerated **from the embedded `COVER_PHOTOS` jpegs themselves** (scratchpad `gen_assets.py`), so ASCII↔develop alignment is exact by construction; threshold `val<0.05 → ' '`. The v36 "full-frame or the develop looks wrong" rule applied to WHITE-paper covers — these develop into black cards, where a subject-shaped grid is exactly right. The six case-study paper covers keep their full frames.
2. **Slide-cover union (`gh` ghosts)**: with subject-shaped grids the Earlier-roles slides no longer share a fill pattern, so `buildCoverLayout` lays the UNION of all `vids` grids: a cell empty on the CURRENT slide but inked on another gets an item flagged `gh` that **lands invisible** (same land-invisible path as nav/tw items; also excluded from the photo-develop dissolve, which used to force-write opacity). `facetGoVideo` keeps `gh` truthful per swap: new-grid space + visible cell → new `vsMode:'fade'` (out-and-back arc dissolving by ~60%, geometry untouched); new-grid ink + invisible cell → the existing `'write'` flight. Piano grids are fully filled, so nothing changes there.
3. **Education = four logo cards**: titles are the INSTITUTIONS now (IT University of Copenhagen / Ikast-Brande Gymnasium / Aalborg University / Askov Højskole; programmes moved into the subs), each with an `img` that develops into the crisp logo — new `ASCII_COVERS`+`COVER_PHOTOS` entries `itu`/`ibg`/`aau`/`askov` (34×15, logos composited on black 512×265 cards; dark marks brightness-boosted, the near-black Askov wordmark rendered as a white silhouette, `gamma 0.72` lift on the edu grids). **The ITU MSc is new content**: Software Design, Aug 2026 – 2028, Business Analytics specialization (AI + big data). Chronological clockwise like Work — array `[ITU, IBG, AAU, Askov]` walks ITU → AAU → Askov → IBG.
4. **`BTN_FONT` gained `Ø`** and titles go through `stencilSafe()` (keep any char the bitmap face has, else per-char `asciiSafe`) — "ASKOV HØJSKOLE" renders with a real slashed O instead of "HOEJSKOLE". `buildStopLayout`/`buildCoverLayout`/`buildContactLayout` all use it; plain (case-study) titles still use `asciiSafe` for the helvetiker font.
5. **Work stop**: Concentrix moved between OW and Nordic (array `[OW, Earlier, Concentrix, Introtech, Nordic]` → clockwise OW → Concentrix → Nordic → Introtech → Earlier) with its real dates `Jan 2026 – Jul 2026` (card says "Seven months").
6. **One vertical-switcher idiom**: the piano facet's v67 skip-track mark is gone — EVERY multi-`vids` cover gets the `addUDArrows` up/down pair (`vprev`/`vnext`), matching Earlier-roles/Volunteering. `VNEXT_ART` is deleted.
7. **Entry-gated DOWNLOAD (`pdfEntry`)**: a gallery entry with `list` + `pdf` can name which entry the pdf belongs to (Volunteering: `pdfEntry:1`, the Tutor certificate). The button's items are flagged `pg`, land invisible while gated, ease in/out on highlight moves (opacity, so invert-safe), and the hit rect dies via `b.gone` (checked in `facetButtonHit` + skipped by the pulse loop). Volunteering also lost its sub line, swapped to Vice-chairman-first, and the entry gap grew 0.55→1.05.
8. **Chess**: the `chessboard` cover was regenerated to mirror the v66 DOM board it develops into (green board + name/clock bars + control row, rendered offline with the real neo pieces; Julsgaard black at bottom); the Nixkram game's `br` is 1812; the tilted club mark moved up+right (`cx0` +0.5, `cy0` +1.4).
9. **Case-study titles are English now** (files/PDFs untouched): "Which VR-sion of You?", "The Black Box in the White World", "The Bus Drives Itself", "Making Sense of Plant-Based Meat".
10. **Contact autofill fix (user report: picking the browser's suggested email turned the field white)**: `#cfields input:-webkit-autofill` CSS — `-webkit-text-fill-color:#fff`, a 1000px black inset box-shadow (beats Chrome's `!important` internal background) and an absurdly long `background-color` transition delay to kill the flash; a separate `input:autofill` rule covers Firefox. Pure CSS, but only reproducible with real browser autofill — eyeball it live if it regresses.

(v69 also hid the journey rail until the first travel beyond Welcome and dropped its numbering — see `docs/journey.md`.)

## v70: chess captions say the time control, caption-first club mark

**v70 — chess-facet copy + mark polish (user round).** Interests-stop only (~3.3k of the pool — no budget risk; the changes *remove* glyphs).

1. **Match-list captions name the time control, not the result**: all three `CHESS_GAMES` caps are now `vs <opponent> (<rating>) - Bullet` (results still live in the code comments + the PGNs themselves).
2. **The tilted club mark is caption-first**: in `buildCoverLayout`'s `mark.side` branch the wrapped `cap` lines now lay out ABOVE the pawn (block-local layout swapped; the `bH` accounting is order-independent so total height/rotation/hit-rect math is untouched). The `cap2` ("chess.com ->") line is gone from the config — the whole block is still one `link` hit rect, so the affordance survives. The mark itself renders smaller via `mark.s:0.24` (default 0.34).

3. **Typeset items carry `tf:1`** (same round, second pass): every prose push site (both `addLine`s, tracklists, the chess match list, highlight-list entries, mark captions, contact labels/field frames, welcome calendar labels) flags its items, and the partition funnel picks `glyphGeoT` (the active UI font's geometry) for them — the dev-panel **UI font** switcher now restyles the assembled 3D text too, not just the HTML. Layout metrics are font-independent by construction (same monospace advances, same glyph counts — no budget impact anywhere). Full mechanics in `docs/rendering.md`; the TTF subsets live in `fonts/`.

## Contact stop: one flipped facet (v59; camera swivel + embedded form v64)

The opaque HTML fields sit above the canvas. During hold, `cfShowThomas()` projects the small
figure's backing tiles into a single black path on the white `#cf-thomas-mask`. This lets him
appear in front of field backgrounds and typed text while the inputs still receive clicks.
The mask is removed when he disappears or the form closes.

**Contact stop — one flipped facet (v59, reworked v64).** The contact stop's 3-facet ring (GitHub / LinkedIn / Write-me) is gone; everything shares ONE facet, hung **behind** the arrival direction so the docked view reads against the face the journey just crossed instead of the void past the chin. Mechanisms: (1) **`flip:true`** on a stop makes `assembleStop` add π to `yaw0` (the whole panorama rotates — every dy is relative to it). **v64 replaced the post-landing pan with a mid-travel swivel**: `departTo` flags the flight (`flight.flip`, gated on assemble mode) and `frame()`'s flying branch premultiplies the camera quaternion with a world-up rotation of `π·g`, `g=easeInOut((prog−0.55)/0.43)` over the descent — every travel style's own arrival blend still levels toward down-path, and the flip yaws the result, so the two compose into ONE continuous pan that reaches exactly π at touchdown (the pose `assembleStop` hangs facet 0 at — `dock()` needs no re-aim and `freeYaw` stays 0; the old `freeYaw=-π` line is gone). Direct entries (`beginEnter` → the `entering` state) flip the target quat outright, so the dive aims at the scene the whole way. Departures FROM contact were already fine (the flight's departure-gaze slerp starts from the flipped camera). Verified headless: the swivel completes during the descent (the assembled form is framed before touchdown), and the facet fires on the first docked frame — letters fly in as you land. (2) **`contact:{marks:[…]}`** routes facet 0 through `buildContactLayout` (hFit 0.92 since v64): stencil title, the **embedded message form** (glyph field-frames + projected HTML inputs — see the v64 section above; no body text anymore), the SEND stencil row, then the marks at `CONTACT_MARK_S` 0.40 — gh/li with whole-mark `kind:'link'` rects, discord with `copy:` → `kind:'copy'` (clipboard + flashHint; Discord has no public profile URLs). Mark cells are NOT flagged `btn`, so the button pulse never flattens their luminance shading. No develop, no READ MORE. Auto tour: single-facet stops don't sweep, so contact just dwells, unchanged. Panel mode ignores all of this (no facets, unflipped `poseAt` gaze, no form).
