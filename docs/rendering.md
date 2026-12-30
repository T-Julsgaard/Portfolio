# Rendering, load animations, bloom and dev tools

## 2026-12-30: Welcome disco lights

`discoWall()` draws the halftone spots and then the foreground cell backgrounds in one transparent
`InstancedMesh`. It reuses the glyph shader for billboarding and instance opacity. Its own material
disables depth writes and its render order is −2, before the calendar tiles (−1) and glyph pools (0).
Keep these settings local to the wall. The ordinary pools still handle the mirror ball and chain.
See `welcome-stop.md` for the moving silhouette and cleanup.

## 2026-12-29: glyphs beyond the portrait

The side columns and the ENTER word use extra proxies from `acquireGlyph(ch)`, released with
`releaseGlyph(g)`. They share the pools but are not in `textMeshes`, so code that loops over
`textMeshes` (theme, raw, `terrainHome`) does not touch them.

## 2026-10-05: initial scale and browser zoom

The existing `width=device-width, initial-scale=1.0` viewport starts the page at
100% mobile scale, and scene entry resets `dockZoom` / `dockZoomT` to 1. A normal
website cannot reset an origin's saved desktop browser zoom; the browser owns that
setting. Do not try to infer a zoom correction from `devicePixelRatio`, which also
includes display/OS scaling, or counter-scale the scene with CSS. Keep the current
DPR-aware buffer resizing and use Ctrl+0 for the local browser's 100% setting.
The requested automatic visitor-browser reset requires browser/extension control
outside the site's APIs; no such reset is claimed by this implementation.

Deep reference for the glyph rendering pipeline and everything that draws frames. Read this before touching the instanced-pool system, syncPools, glyph geometry/materials, the load/intro animations, the FOV/bloom automation, or the dev panel.

## 2026-10-05: isolate the remaining soft overview and identify deployment

The reported screenshots show the Raw overview, which bypasses EffectComposer;
the previous buffer fix therefore did not address their softness. The actual
screenshot tabs still measured localhost DPR 1.1 (110% zoom), canvas 1919x918
against a 1745x835 CSS viewport, while the live origin measured DPR 1, canvas and
CSS viewport both 1920x919. Render controls, font and desktop profile matched.
Opening the exact same current file through 127.0.0.1 used DPR 1 and produced the
sharp portrait. The launcher briefly used that loopback-IP origin, but this caused
YouTube error 150 on many music embeds (see `docs/music-bar.md`). It now opens
localhost again and retains its existing cache buster/server behavior. Browser
preferences remain per origin; reset localhost zoom to 100% with Ctrl+0 for the
same sharpness instead of changing the preview hostname.

Fresh HTML comparisons identified the public build as commit 8c3f3f0 and the served
local file as 0060f06 before this launcher update. The local server's HTML matched
index.html exactly. All four embedded blobs, glyph geometry, applyRaw and overview
framing matched the published version. Pending local differences were navigation
headers, Chess Review video/copy, resisted docked look and composer resolution.
This is an observation from this diagnosis, not a permanent deployment manifest.

## 2026-10-05: crisp composer output at browser zoom and HiDPI

Localhost and the deployed origin can have different saved Chrome zoom levels.
During diagnosis, localhost was at DPR 1.1 (110% on this display) while the live
site was at DPR 1 (100%), with matching Render controls and desktop profiles.
The launcher only serves/opens the site; it does not set browser zoom or quality.
For equally sized UI, reset the local browser tab to 100% with Ctrl+0.

Three.js 0.160.0 EffectComposer adopts the renderer pixel ratio, but a supplied
render target initially keeps its CSS-sized allocation. Call composer.setSize()
right after construction to allocate the multisampled buffers at effective pixel
size before the first processed frame. On the existing debounced resize callback,
synchronize its pixel ratio when it differs from the renderer, then set the current
CSS size. This prevents initial upscaling and stale resolution after browser zoom
or monitor/DPR changes. Normal same-DPR resizes keep their single resize call.
Desktop DPR cap 2, half-float/4x MSAA, phone DPR cap 1.35 (1 with Save-Data), byte/
no-MSAA targets, bloom chain and canvas rendering remain the authored profiles.

## v96: phone rendering profile, progressive build and resilient lifecycle

`html.mobile-ui` selects an intentionally lighter rendering profile without altering the
desktop profile. Phones cap renderer DPR at 1.35 (1 under Save-Data), create the WebGL
renderer without canvas antialiasing, and use an unsigned-byte, non-multisampled composer
target. Desktop still uses the authored DPR-2, half-float, 4x-MSAA path; warnings elsewhere
in this document about preserving that quality continue to apply to desktop.

The 13,268-glyph construction loop uses the same glyph builder and pools in both profiles.
Desktop builds it in one batch. Mobile yields to the event loop after every 480 glyphs and
updates `#mobile-status`, keeping touch, paint, and browser watchdogs alive during startup.
The font error path and `webglcontextlost`/`webglcontextrestored` handlers now expose a
visible mobile status instead of leaving an inert canvas.

Desktop still uses its selected progressive intro. Normal phone startup uses `surface`,
which avoids allocating the progressive animation's additional 16,830 proxy glyphs.
Save-Data or Reduced Motion skips the intro entirely, reveals the real pools, and places
the camera at overview. These branches are mobile-only; replay/dev modes remain available.

Reduced Motion also disables a persisted auto-tour preference, shortens entry/exit,
inter-stop and dock blend clocks, and disables docked camera breathing; Save-Data also
chooses the instant phone reveal in addition to changing DPR. Stats and traffic load once per page,
including on phones. Tab visibility changes do not trigger requests. The phone overview camera distance is derived
from the real portrait span, current aspect, and `BASE_FOV`; desktop retains the authored
distance exactly. See `docs/mobile.md` before changing any of these guards.

## v94: author controls removed from the public interface

The bottom-left Dev Tools and ASCII Generator launch buttons are absent from the shipped
markup. Both panels, their controls, and their bindings remain in source because those
controls also initialise the approved production values and are useful when authoring a
future revision. The last live profile was captured before removal and matches the factory
defaults in `CTRL_DEF`, including the Welcome, journey, typography, render, music-volume,
and playlist-order defaults. Launcher bindings are null-guarded so the production markup
does not throw during startup.

## v77: Raw route settles before exit motion ends

Exit still drives palette, fog, vignette, exposure, and bloom from the eased
`journeyT` clock. At `journeyT <= 0.035`, the renderer now calls `applyRaw(true)`
while the overview camera has a small amount of easing left. The visual blend is
already effectively Raw, but the remaining motion masks the final binary switch
from the composer route to the exact raw renderer. The completion branch retains a
guarded fallback so interruptions or unusual `journeyFrom` values still finish Raw.

## v76: Raw remains a roam-state invariant

Saved dev defaults are applied after the control bindings initialise. A previously
saved unchecked `toggleRaw` could therefore override the intended initial overview
state even though exit and intro replay correctly restored Raw. Startup now
reasserts `applyRaw(true)` after `applyUserDefaults()` whenever the UI is in overview.
Manual changes still work for the current state, but an old saved journey-rendering
preference can no longer make a fresh roam view processed.

## v74: dock-time processing and adjustable develop speed

Roam-to-journey travel now stays completely Raw. `dock()` clears the Raw control and calls `beginProcessingFade()` only at touchdown; `processingBlend` then uses its own 900 ms eased clock while the stop assembles. This avoids making the processed portrait appear abruptly during the visible descent while preserving processed typography and imagery throughout journey mode. The exit blend remains tied to `journeyT` before exact Raw restoration.

All tile-development effects share **Image develop speed** (`coverSpeed`, factory **1.5x**, range 0.5x-3x). `photoStagger()` and `photoTileMs()` scale the base 330/210 ms timings for cover photos, GitHub calendar development, video stills, and both halves of the chess reveal. `PHOTO_DELAY` remains a fixed reading pause; the control changes the reveal itself, not when it begins.

## v73: eased Raw-to-journey processing

Entering no longer flips **Raw (no processing)** in one rendered frame. `beginProcessingFade()` unchecks the control but drives `processingBlend` from the same eased `journeyT` as the camera. A shared glyph-shader uniform blends raw white into the authored palette; fog range, vignette opacity, tone-mapping exposure, and bloom participation ease on the same clock. Exit reverses the blend before `applyRaw(true)` restores the exact renderer-only overview. Manual Raw changes remain immediate and exact.

## v72: overview distance and Raw lifecycle

The overview camera starts exactly 20% farther from the face than the previous framing: `frontPos2.z = midZ + (farDist*0.55-midZ)*1.20`. This is derived from the real portrait bounds, so future portrait swaps retain the ratio rather than inheriting a fixed world-space offset.

**Raw (no processing)** is now a state convention as well as a dev toggle. It is checked/applied on initial overview and whenever the visitor exits or replays the intro; `beginEnter()` unchecks it and starts the v73 processing fade with the journey transition. Thus free roam shows the raw Grainrad portrait, while Welcome and all journey stops use the processed journey rendering. `CTRL_DEF.toggleRaw` is `true`, matching the overview factory state.

## Portrait data and glyph geometry

The portrait data (as of v18) is a direct Grainrad ASCII generator export (172×157 grid, standard charset `.:-=+%#@*`, all-white). The 19 frames in `PROGRESSIVE_FRAMES` (34 → 3,791 glyphs, coarse → fine) drive the "Progressive" load animation; unlike the pre-v18 set (which came from Grainrad itself), they are generated offline by downsampling the embedded `asciiData` onto coarser grids (5 → 64 columns, representative glyph per cell = fine glyph nearest the cell centre, cell z = mean depth) — so a portrait swap requires regenerating them from the new data. Bounds/constants (`centerX/Y`, `spanX/Y`, `midZ`, `farDist`, fog, the journey path and its terrain heightmap) are all derived from the embedded `asciiData`, so swapping the portrait data automatically re-scales the whole scene. Glyph geometry is cached per unique character (`glyphGeo`) and shared across all instances — required at this glyph count — with a dash fallback for symbols the helvetiker font lacks (`∏ ∑ √ ÷ ≠ ≥ ≤ ×`). Since v28 the geometry is a flat `ShapeGeometry` (same font outlines the old extruded TextGeometry used; the 0.02 extrusion was invisible on billboarded unlit glyphs and doubled the triangle count).

## Rendering architecture (v29 instanced pools; v50 upload skip)

**Rendering architecture (v29 — instanced pools).** The 13,268 glyphs are NOT individual meshes anymore (they were through v28, which was the old-hardware bottleneck: 13k draw calls + per-object matrix/cull/sort work every frame). Each unique character owns one `InstancedMesh` (a "pool", 9 for the portrait charset, more created lazily for assembled stop text); a glyph is a lightweight `Glyph` proxy `{position, scale, visible, material:{color,opacity}, geometry, userData}` holding a slot in a pool, so all animation code manipulates proxies exactly like the old Meshes. Assigning `.geometry` (the facets' mid-flight character swap) moves the glyph between pools. `syncPools()` rewrites the instance buffers only on frames where glyph state changed (`glyphsDirty` — every animation path sets it; a missed path shows up as glyphs frozen until the next dirty frame, so set it when adding new animations). **v50**: `syncPools` additionally compares every value before writing (in f32 via `Math.fround` — the proxies hold f64, the arrays f32, so raw compares would never match) and flags `needsUpdate` per attribute per pool only when bytes actually changed — a settled docked stop (where `updateAssembly` marks `glyphsDirty` every frame merely because facets exist) uploads nothing, and e.g. the gallery's button pulse re-sends only the `#` pool's colors instead of all ~1MB of instance data. `glyphsDirty` semantics are unchanged — keep setting it from every animation path; the compare only skips bytes-equal GPU uploads, so it cannot cause the frozen-glyph failure mode. Billboarding is free: instance matrices carry translation+uniform-scale only and the camera quaternion (`BB_UNIFORM`/`uBB`, one shared uniform) rotates glyph vertices in the vertex shader via `GLYPH_MAT.onBeforeCompile` (which also adds the per-instance `instanceOpacity` attribute; per-instance color rides the built-in `instanceColor`). All pools share the single `GLYPH_MAT`; pool geometry is a *clone* of the `glyphGeo` cache entry because the generator preview still uses the cache geometry on plain Meshes. Photo tiles get `renderOrder=-1` (draw before the pools) to preserve the old per-mesh depth-sort behavior during the develop. A `renderDirty` flag forces repaints for non-camera changes (dev sliders, invert/raw, generator); a fully settled overview skips rendering identical frames. Known acceptable deviation: overlapping *semi-transparent* glyphs blend in pool/slot order rather than exact depth order, visible only mid-animation on black — the settled scene is unaffected. The generator preview (`genPreviewMeshes`) still uses plain Meshes.

## Text baseline fix (v59)

**Text baseline fix (v59).** `glyphGeo` centers every character on its own bounding box (right for the portrait's symbol field, and unchanged), which left assembled text with no common baseline — periods/commas floated at mid-line height, descenders rode up, every word wobbled vertically. `chBase(ch)` (defined next to `glyphGeo`) returns the per-character y-offset (font units × glyph scale) that restores the typeface's own baseline, using the pre-center bbox midpoint recorded in `geometry.userData.cy` ('H' is the reference, so capitals didn't move; the font-fallback dash stays centered). Applied at text PLACEMENT only: `buildStopLayout`, `buildCoverLayout`'s `addLine`, the welcome title/month/weekday labels, and the commit-banner letters. Image grids, calendar day cells, the mini-me and the '#' stencil buttons keep the centered look, and the terrain is untouched by construction (shared geometry cache, no geometry change). Any NEW in-scene text should add `chBase(ch)*s` to its per-character y the same way.

## Load animations

**Load animations** (selectable in dev tools, replayable): `progressive-soft` (default, v22 — same coarse→fine ramp, but instead of the final hard cut the 13k real glyphs dissolve in individually over ~2.2 s, staggered with a slight peaks-first bias, while the held last frame melts away underneath; the camera push-in spans the whole run so the finish has no jump), `progressive` (the original ramp — resolves through the 19 frames, then snaps to the full portrait; the snap is a ~3.5× density jump, which is why the soft variant exists) and `surface` (the ember/parallax reveal: glyphs surface out of the relief, igniting hot then cooling, while the camera arcs from a close 3/4 angle out to the overview). `beginIntro(mode)` is the single entry point.

## Intro reveal (the surface load animation)

**Intro reveal** (the `surface` load animation): on load, all glyphs start at scale 0. A multi-seed flood fill (Game-of-Life-style, 8-neighbor Moore neighborhood over the real sparse grid, randomized branch order + jitter + occasional early "sparks") assigns each glyph a delay, so the portrait spawns into existence organically rather than as a uniform ripple. Runs once, self-terminates. (The default load animation is now `progressive-soft` — see the intro/animation notes above.)

## Journey FOV/bloom automation (v33, retuned v34, v50 perf)

**Journey FOV/bloom automation** (v33, retuned v34): a factor `journeyT` (0 in free roam … 1 at a stop) drives FOV widen `BASE_FOV`→`JOURNEY_FOV` (52→80) and bloom fade-to-0, applied in one place at the end of `frame()`. **v34 fix**: journeyT is no longer an independent exponential smoother — that ran fastest at t=0, so the FOV widened *before* the ease-in camera dolly began moving, which read as a zoom-out-then-in. Instead each state branch sets journeyT from *its own* eased transition progress: entering `journeyFrom+(1-journeyFrom)*ek`, exiting `journeyFrom*(1-ek)`, steady overview/journey pinned to 0/1. So FOV+bloom ride the exact same `easeInOut(k)` curve as the enter/exit camera move — slow at both ends, synchronized. `journeyFrom` (captured in `beginEnter`/`beginExit`) keeps an interrupted/reversed transition continuous. The dev bloom sliders write a separate `baseBloom` object (the overview target); the live pass is `bloom.* = baseBloom.* * (1 - journeyT)`, so sliders and automation never fight — free roam shows the slider values, a docked stop shows zero. **v50 perf**: at strength exactly 0 — i.e. every docked frame and every stop-to-stop flight, since `journeyT===1` pins it there — `bloom.render` is wrapped to short-circuit to the pass's own base blit (the byte-identical first step the full pass runs), skipping the high-pass, ten separable blurs, composite and additive blend (~13 fullscreen GPU passes/frame) whose contribution is mathematically zero (`bloomStrength*(…)=0`, additive `+0`). The pass CHAIN is untouched (scene still renders into the 4× MSAA half-float target and blits through the same material), so blending/tone-mapping spaces are unchanged — do NOT "optimize" further by disabling the pass or dropping `antialias:true`/the composer at strength 0: that reroutes the scene straight to the canvas, where transparent glyphs blend in 8-bit sRGB instead of linear half-float, which is visibly different. Any strength > 0 runs the original full path. The four per-state `camera.fov=…` writes were collapsed into this one (flight's `fovBoost` hoisted). Since journeyT only changes during entering/exiting (states that always render), the overview idle-skip needs no special-casing.

## Dev tools

**Dev tools**: gear icon (bottom-left) opens a panel for live-tweaking bloom strength/radius/threshold, FOV, fog near/far, vignette toggle, journey **Path Height** (rebuilds the path live), **Load Animation** and **Stop Info** dropdowns. (Bloom/FOV sliders feed the automation above — see that note.) A **Raw (no processing)** toggle (v19) bypasses every layer added on top of the grainrad export — the whole EffectComposer/bloom path (frame loop falls back to `renderer.render`), ACES tone mapping, fog (`scene.fog=null`; `sceneFog` keeps the tuned object), vignette, and the `#e8ecf3` tint (pure `#ffffff` instead) — reproducing the raw generator scene's look. The composer renders into a 4× multisampled half-float target, because EffectComposer otherwise drops canvas MSAA and visibly aliases glyph edges.

**UI font switcher (v70, extended to the scene the same round; default changed v81)**: Render section ▸ **UI font** select (`#uiFontSelect`) swaps between the classic system-mono/helvetiker pairing and five faces (IBM Plex Mono, JetBrains Mono, Space Grotesk, Inter, EB Garamond). IBM Plex Mono is the factory default. A one-time `pf_ui_font_default_rev` migration promotes both the legacy `pf_ui_font` value and `pf_user_defaults.uiFontSelect` for existing browsers; choices made after that migration remain user-owned and persist normally. Two halves, one control:
- **HTML/UI text**: `applyUIFont` sets `document.body.style.fontFamily` (the `UI_FONTS` table); Google Fonts stylesheets inject lazily on first use.
- **Danish ø** in “Askov Højskole” survives `asciiSafe`. Both geometry caches use `glyphShapes`, which uses the native letter when available. For ASCII subsets it draws a diagonal across the active font's lowercase o within the same glyph, preserving the baseline and advance. Stencil headings already have an uppercase Ø in `BTN_FONT`.
- **Assembled 3D text**: `setSceneTextFont` loads a LOCAL subsetted TTF (`fonts/*.ttf`, ASCII 0x20–0x7E, ~17–43 KB each, generated with fontTools instancer+subset at wght 400) via `TTFLoader`→`FontLoader.parse`, sets `TFONT`/`TFONT_ID`, and `reassembleDocked()` rebuilds the stop so the letters fly into the new letterforms. `glyphGeoT(ch)` mirrors `glyphGeo` exactly (size-1 ShapeGeometry, `computeBoundingBox` guard, pre-center `userData.cy`, `center()`, 0.6 x-squeeze) with cache key `fid:ch` and `userData.poolKey`, so **advances, wrapping and glyph counts are byte-identical across fonts** — only letterforms change; the case-studies glyph budget is untouched by construction. Only items flagged `tf:1` at layout time follow the font (stop bodies via both `addLine`s, tracklist/match-list/list-entry lines, mark captions, contact labels + field-frame chars, welcome month/weekday labels — i.e. every `chBase` call site); terrain, ASCII covers, stencil `#` blocks (buttons/titles/nav/banner), calendar cells, mini-me and arrows stay helvetiker. `chBase` is font-aware (per-font 'H' reference `_chRefT`, reset on swap) so baselines come from the active face. Pools: `poolFor(key, refGeo?)` keys by `poolKey` (`fid:ch`) for font glyphs and plain char otherwise; `Glyph.set geometry` resolves via `_poolByGeo` first, so the same char in two fonts lives in two pools and the mid-flight geometry swap just works. 'mono' keeps `TFONT=null` → byte-identical classic behaviour. A stale async load (user re-picked before it finished) is dropped; a char missing from the subset falls back to the classic glyph. Choice persists in `localStorage pf_ui_font`; registered in `CTRL_DEF`/`SECT_CTRLS.render` for Set-default/Reset.
