# Music bar (YouTube streaming player)

## Volume and controls

The slider, wheel and `pf_music_vol2` use the same 0–100 scale. Only `musicLevel()`
converts it to YouTube levels (`playerVolume()` adds the fade). The lower half maps to 0–15 and the upper half to
15–45. The default 50 maps to 15. Positive settings have a minimum level of 1
before the fade. Apply the fade after conversion on every player write, including
startup, engagement and resume. Zero also mutes the player.

The vertical range sits directly below the speaker, with maximum at the top.
Keep the speaker group at the full height of the bar so the pointer can reach the
range without leaving the hover area. The range is absolutely positioned to keep
the transport and track title stationary. Keyboard focus also reveals it. Controls
use accessible names and the track link uses an accessible description without
native hover tooltips.

The range has a transparent hit area (38 px wide on desktop, 48 px on phones).
Only the line and thumb are visible. `syncSlider()` updates the native value
and `--level` together so the bright part of the line follows the thumb, even
after a wheel adjustment or unmuting from zero. The line grows down using
`background-size` and the thumb scales in with a slight overshoot. Neither
transition moves the input. Reduced motion skips the reveal and the thumb pop.

## 2026-12-31: the music gives way to a recording (`window.musicBar`)

The user feared that a song could start over the piano. It could, in four ways: at the first key or wheel of the visit (`engage()` runs once
for EACH kind of input, and started whatever was not playing), when a song was still loading at PLAY, when one went from one recording
straight to the next, and by PLAY on the music bar. The old hold pressed the bar's own button, and only if the bar had the class
`playing` at that moment. After a press by hand it even worked the wrong way round.

- `musicHold(who)` / `musicRelease(who)` in the module: `who` is the facet, or `'details'` for the phone's sheet. The music returns when the last
  of them has let go, and never because of one that did not hold it.
- `musicBar.hold()` sets `held`, pauses the player and sets its volume to 0. **Whatever starts the music by itself has to ask `held` first** and
  sets `back` instead: `engage`, `autostart`, `audibleVerdict`, `setTrack`. The PLAYING event is the last guard, because YouTube drops a
  pause that comes while it is buffering. `release()` plays only if `back` is set: it was on, or on its way.
- A press on the bar's PLAY, or a song picked from the list, is the visitor's own wish (`mine()`): the music plays and the recording pauses (event `musicmine`).
- `off`: paused by hand. Then no first key or wheel starts it again.
- `voice()` does every mute and unmute that may happen while `held`: YouTube's `unMute()` lifts a volume of 0 to 5.
- Testing: a stand-in for `iframe_api` with delays for ready, start and pause shows all of this. A real player is needed only for its quirks.

## 2026-12-30: the slider counts for the page's own recordings too

It is where the visitor says what is comfortable, so whatever plays music follows it: the three recordings on Piano, the Chess Review
film, and the same films in the phone's details sheet. Until now they played at full level, about 30 dB over the music at the default
setting, and the mute button did not reach them.

- `window.pageLevel()` gives the slider's level from 0 to 1 (0 = muted), without the fade and without the mute that only waits for the
  first click. The event `pagelevel` says that it has changed. `followSlider(v)` sets an element, also while it plays.
- No correction per file: all four are mastered at -14 to -15 LUFS (measured in the browser with K-weighting and gating), and YouTube brings its songs to -14. **A new
  recording should be as loud**, or it needs a factor of its own.
- The piano recordings play louder than the slider says, also in the phone's details sheet: the two Beethoven films times 2.2, his own piece times 2.4
  (`PIANO_GAIN`, `pianoGain`). The user found them soft next to the songs: first 1.25 for all three, then 1.56 and 1.69, and that was "still too quiet" (2026-12-31).
  The slider ends at level 0.45, so the films reach 0.99 and his own piece stops at 1 just before the end. There is no room for more than this at the top. Not the Chess Review film. `pianoGain` knows his own piece by its element, because `finPrep` gives it a `blob:` address.
- The last fight is clearly louder than the slider says, most of all when the slider is low: `FIN_VOL` in `final-fight.md`.
- iOS ignores `volume` on media elements, for YouTube as well. Mute works there.
- The thuds of the fight (`fgtSnd`) follow the mute button only.

## 2026-12-29: random opener and the song list

Each load draws a random start track, excluding the previous visit's (`pf_music_last`). Next and
previous still walk `TRACKS`. The list has 79 songs.

The equalizer `#m-eq` is now a button that opens `#m-list`: search (accent-insensitive), arrow keys,
Enter plays the first match, Esc or an outside click closes. Rows are rebuilt on open so a custom
order shows. Picking a song unmutes and plays. `.open` must be set before `focus()`, since a hidden
field cannot take focus. On narrow and landscape phones Previous is hidden so the equalizer keeps
its 48 px target.

## 2026-12-31: the visit starts at 50%

`START_VOLUME` is 50 (level 15), on desktop and mobile. 10 (level 3) was "way too low" (the user). The rest of the quiet startup below still
holds with 50 in place of 10: no visit starts louder, a quieter saved setting is kept, and unmuting from zero gives 50.
The setting is saved as `pf_music_vol2`. The old `pf_music_vol` counts only below 10 and while there is no new one: a 10 there was mostly the
old default, saved by a press on the mute button, and would have kept every returning visitor at the old level.

## 2026-10-05 - quiet startup (the 10% is now 50%, see above)

`START_VOLUME=10` is the default on desktop and mobile. Each page load caps any
saved volume at 10%, while preserving saved zero or quieter levels. Invalid saved
values fall back to 10%. Slider/wheel changes still allow the full 0-100 range
during that visit and persist normally; the existing fade and mute logic remain.
Unmuting from slider-zero restores 10%, avoiding the previous 40% jump. Browser
checks cover fresh, saved 25%, 5%, zero, and invalid settings, plus manual increases
and zero-volume unmute. Perceived loudness still needs a real-device listen.

## 2026-10-05 - local preview must use localhost

The launcher must open `http://localhost:8123/`. Switching it to `127.0.0.1`
to avoid an origin-specific saved browser zoom caused YouTube error 150 on the
first five songs, making the playlist start at Prince of Denmark. With the same
files and server, Gorillaz plays on localhost. Public embed metadata also reports
the first four sources unavailable with the IP referrer and playable with the
localhost referrer; the fifth (Mac DeMarco) still reports unavailable. The mass
skipping is an origin-dependent restriction, not a reason to replace the playlist.
Desktop and explicit mobile
playback both use the same supported hostname. If localhost looks soft, reset
browser zoom to 100% with Ctrl+0 instead of changing the preview hostname.

## v96 - explicit phone playback and touch-sized controls

The phone track link has a 48 px line height, with 16 px transport icons inside 48 px buttons. Landscape limits the player width beside Enter portfolio and hides the decorative equalizer. The project dialog covers the inactive player.

Desktop retains the established muted-autostart/first-engagement state machine described
below. Under `html.mobile-ui`, startup prewarms the YouTube IFrame API script but creates
no player and attempts no audio. When the API is ready, pressing Play or the speaker is
explicit media intent and creates the player synchronously inside the activating gesture.
If the API is still loading, that tap becomes a visible prepare step and ready state asks
for a second tap; never silently spend the transient iOS activation and start later from a
callback. API failure exposes a retry state. An unrelated drag through the portfolio must
never create the player or start phone audio.

Phone controls are 48 px and carry dynamic `aria-label`/`aria-pressed` state. Pressing the
speaker or using keyboard focus exposes a 48 px-wide vertical range target; outside
touch dismisses it. The bar and playlist remain inside top/right safe areas. Large piano recordings in
the mobile Details sheet use `playsinline` and `preload="none"`; music/video handoff still
uses the existing shared player functions.

## v92 - slider zero is a real player mute

`effMute()` includes `vol === 0`. Dragging the range input to the bottom therefore calls the
YouTube player's `mute()` in addition to setting its volume to zero; this closes the
low-level leakage some embeds produced while technically unmuted. Raising the slider above
zero still clears the user's mute flag, and the mute button's zero-volume restore-to-10
behavior is unchanged.

Deep reference for the top-right music pill, its hidden YouTube IFrame player, the muted-autostart machinery, the playlist-order modal and every regression this system has had. Read this before touching anything music-related.

**Music bar** (v30; playlist grown to 78 tracks in v32): a minimal fixed pill in the top-right corner (`#music`, styled like the journey buttons — 10px uppercase mono, hairline border, blur backdrop) streaming the playlist through a hidden 2×2 YouTube IFrame player (`#yt-audio-wrap`). It's a self-contained plain `<script>` IIFE just before the main module — playlist lives in its `TRACKS` array (id + "Artist — Title" label; adding a song is genuinely plug-and-play — append one entry, the bar auto-skips any that turn out embed-disabled). New batches are parsed offline from a links markdown and oEmbed-checked for dead/private IDs before insertion. UI: 4-bar CSS equalizer (animates when `.playing`, staggered opacity pulse while `.wait`ing for the stream), marquee title (ping-pong `--mq`/`--mqd`, only when the label overflows 172px; the title is a link to the video on YouTube), prev (restarts after 3 s, classic behavior), play/pause, next, and volume (slider expands on hover; scrolling anywhere on the bar nudges volume and flashes the slider via `.volshow` — `stopPropagation` keeps it from charging the journey departure; window pointer handlers already ignore non-canvas targets). The IFrame API script preloads at startup but the embed is only created when playback first starts, so autoplay-with-sound rides the gesture + `allow="autoplay"` delegation; track end auto-advances, embed-blocked videos are skipped (label "stream unavailable — press play to retry" after a full failed cycle; play resets the streak), and volume persists in `localStorage` (`pf_music_vol2`; **default 50%**, with saved startup volume capped at 50%). **Autostart** (v33, reworked v35, repaired v45): browsers block *audible* autoplay without a user gesture but always allow *muted* autoplay, so v35 begins playback **muted the instant the page loads** (`setTimeout(autostart,0)` — the equalizer runs, the clock ticks) and **unmutes on the visitor's first interaction**. `effMute() = muted || !engaged` gates every mute/unmute (onReady + `applyVolume`); the first-interaction path (`engage()`) flips `engaged` and unmutes+plays. `engage` is armed as one-shot capture listeners on `mousemove`/`pointerdown`/`keydown`/`wheel`/`touchstart` — `mousemove` is included so on this cursor-driven page the music usually goes audible the moment the mouse moves; the discrete gestures are the reliable fallback since some browsers pause a script-unmuted clip that had no *activating* gesture (mousemove/wheel don't grant activation) — `engage()` is idempotent so the imminent click/scroll recovers it. All paths early-out on the `file://`/failed state. **v45 repair**: the muted autostart silently broke — YouTube stopped honouring the old `onReady → mute() → playVideo()` combo (the embed now checks the muted flag when it *loads*; a player created without it just sits UNSTARTED until a real gesture, which read as "music only starts when I touch something"). Fix: `createPlayer` declares `autoplay:1, mute: effMute()?1:0` in `playerVars`, so the mute flag exists at embed birth; the `onReady` volume/mute/play logic is unchanged and still governs every later transition. If muted autostart ever regresses again, suspect another YT embed-policy change and verify over http with a fresh headless-Chrome profile (default autoplay policy) watching for the `#music` bar reaching class `playing` with no input events. **v52 load-yield**: the engage/gesture listeners already attach during initial parse (in the IIFE, before the module's scene build), so first-gesture detection starts the instant the page opens — but the module's ~13,268-glyph build ran *synchronously* inside the FontLoader callback and froze the main thread for its whole duration, during which no queued `mousemove`/gesture and no YouTube `onReady`/gamble callback could fire (music + mouse felt dead "while the scene loads"). The build (and `beginIntro`) is now deferred one macrotask (`setTimeout(…,0)` inside the font callback), so any first gesture made during the font fetch unmutes and the player is created+started *before* the freeze; since YouTube streams from its own iframe process, audio then keeps playing through the build. The deferral is visually free (the font fetch already dominated the wait). If the build is ever made synchronous again, the "music won't start until I move the mouse a second time / after the scene appears" symptom returns. **Playlist order is user-editable** (v35): dev tools ▸ "Playlist order…" opens a compact drag-to-reorder modal (`#playlist-modal`, built in the IIFE, list of all 78 tracks with grip/number/label, drop-below-lands-after semantics); the order persists in `localStorage` (`pf_music_order`, array of ids — unknown ids dropped, newly-added tracks appended so it survives playlist growth), applied over the live `TRACKS` in place at startup. `MASTER` snapshots the original curated order for the modal's "Reset order". Reordering keeps `idx` pinned to the now-playing track by id. The Begin journey/Free roam buttons moved down one slot (**v47**: renamed **Enter** / **Roam**, both pinned to the same slot `top:53px` since `syncButtons` only ever shows one at a time; they swap in place) to give the bar the corner. **YouTube refuses ALL embeds on `file://` pages** (error 153, empty referer — verified per-track in headless Chrome, v31): music cannot work when index.html is double-clicked, only when served over http(s). The bar detects this (`location.protocol==='file:'` in `onError`) and labels itself "file:// blocks streaming — use open portfolio.bat"; `open portfolio.bat` (repo root) starts `python -m http.server 8123` minimized and opens `http://localhost:8123/` — the double-click way to browse the site with working music. The deployed/hosted site is unaffected. **Fade-in blip fix (v59)**: the 3 s fade-in used to restart from volume 0 on EVERY inaudible→audible edge, but the embed keeps playing at the OLD volume until the PLAYING event arrives — so a quick pause/resume (or a fresh start, where `onReady` set full volume before playback) blipped loud for a beat, then dropped to the restarted ramp. Now `fadeP` (the ramp's progress) persists: a pause freezes it, a resume *continues* it, once it reaches 1 later resumes play straight at the set level with no re-fade, a manual volume change pins it to 1, and every other `setVolume` path (`onReady`, `engage`) writes `playerVolume()` so nothing can outrun the ramp. Net effect: the fade-in happens once — the first time sound reaches the visitor — and pause/resume is level-exact ever after.
