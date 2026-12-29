# Repository traffic archive

**On the site (2026-12-29):** the Chess Review page shows the two totals as facts, each with its history as
a small bar chart made of characters. Totals that have not loaded are left out of the scene. The green SVG
lines remain in the phone Details card.

`scripts/fetch-traffic.js` collects the complete responses from the four GitHub
traffic endpoints for `T-Julsgaard/Chess-Review`: daily views, daily clones,
popular referrers, and popular paths. `.github/workflows/traffic.yml` runs at
03:37 UTC daily and supports manual runs. Collection begins with the real
2026-10-05 snapshot; data already outside GitHub's window cannot be recovered.

## Activation

1. Create a fine-grained personal access token, owned by `T-Julsgaard`, restricted
   to **Chess-Review**, with repository **Administration: read**. Metadata read is
   granted automatically. It needs no code write permission.
2. In **Portfolio** → Settings → Secrets and variables → Actions, create the
   repository secret **TRAFFIC_TOKEN** with that token. Do not paste it into chat,
   commit it, or reuse the existing `STATS_TOKEN` (which only has `read:user`).
3. Push the local implementation commits to the default branch (`main`).
4. In Portfolio → Actions → **Archive Chess Review traffic** → **Run workflow**,
   run once and check that both collection and the archive commit succeed.

The token is provided to the collector as `GH_TOKEN`, never logged or saved.
The workflow's separate built-in `GITHUB_TOKEN` has `contents: write` on Portfolio
and commits only `data/traffic/chess-review/` as `github-actions[bot]`. It pulls
with rebase before pushing, with three attempts to accommodate the existing stats
workflow. Traffic runs are serialized. Local development does not push anything.

## Saved data and invariants

All files live under `data/traffic/chess-review/`:

- `snapshots/YYYY/<UTC timestamp>.json`: immutable observations for each successful
  run, containing the exact four endpoint responses, including any future extra
  API fields. Referrers and paths must remain snapshots: they are overlapping
  14-day top-10 lists, not daily records that can be summed.
- `history.json`: views and clones by UTC date. Repeated observations **replace**
  the count/unique value for that date, with `observedAt`. Corrections and the
  partially complete current day therefore update without inflating totals.
  Older dates remain permanently; dates not returned by GitHub are not fabricated
  as zero. `firstCollectedAt` and `lastCollectedAt` describe archive coverage.
- `summary.json`: the latest API-reported 14-day views/clones totals and their
  corresponding rolling unique counts, plus `generatedAt` and repository identity.
  Its additive `totals.views` / `totals.clones` objects sum the deduplicated daily
  history across the entire recorded period. Each contains `count`, `from`,
  `through`, `recordedDays`, and `missingDays` within that date span. Overlapping
  date corrections replace their previous contribution to the total; the totals
  continue to grow after dates fall outside the live API's 14-day window. No
  lifetime unique count is calculated. The portfolio displays total clone and
  view **events**, not unique people, extension installs, or unrecorded history.
  `trends` supplies at most 28 chronological bins for each metric across the full
  recorded date span, shared between both graphs. Short histories use daily bins;
  longer histories use the mean count per observed day in each bin. Empty bins are
  `null`, while known zero days stay zero. Raw snapshots and full daily history are
  still retained; this compact representation bounds the display's point count.

All responses and existing history are validated before writing anything. API
errors, missing tokens, malformed responses, or corrupt history abort without
replacing the last good published data. Files are written through temporary-file
renames, with the raw snapshot first and the display summary last. A filesystem
failure between writes can leave a saved snapshot ahead of history/summary; retry
collection after fixing storage. Do not delete the snapshot.

GitHub retains only the last 14 days. Daily runs give missed jobs room to recover,
but an outage longer than the retention period still loses data. Daily unique
visitor/cloner counts cannot be added to obtain lifetime unique people. GitHub
reports full clones, not fetches; traffic to the deployed app is a separate metric.
Referrers and paths are limited to the top 10, so the archive captures all data the
API exposes, not every individual event.

## Portfolio display

The Chess Review `PORTFOLIO_PROJECTS` record owns the traffic path, remote URL, and
clone/view labels. The shared formatter drives two separated totals on one
horizontal line above the video, the mobile project dialog's compact two-column
footer, and the readable project card in Details. **Total GitHub clones** and
**Total GitHub views** cover all recorded dates. Each has a thin green line graph
directly below it, without axes, dates, captions, or a recent-window comparison.
Both profiles use the same SVG generator with unquantized bin values. Desktop
projects the lines onto the facet plane; mobile shows them in the native footer
and card. Each metric scales to its own peak; the graphs show change over time,
not relative clone/view magnitude. Unknown bins break the line, known zeros lie
on the baseline, and isolated observations appear as points.
Missing totals show `--`; a missing trend produces no graph. Older summaries without `totals` never silently
substitute the 14-day count for the full recorded total. Dates and rolling-window
values remain in the archived data for future use.

The deployed site reads the public summary from Portfolio's `main` branch at
`raw.githubusercontent.com`, with the deployed JSON as a fallback. This avoids a
stale Pages artifact: bot commits using `GITHUB_TOKEN` do not trigger Pages builds.
Local loopback previews read the local summary. The browser never receives a token
or calls the authenticated traffic API. Both profiles request the summary once per page
load. Returning to the tab makes no new request. If the response arrives during
playback or a transition, the glyph layout uses it on the next project selection.

## Checks and troubleshooting

Run `node --test scripts/fetch-traffic.test.js` with Node 20+ (the desktop runtime
also supplies Node). Tests cover raw-response retention, date replacement,
corrections/zero counts, totals beyond 14 days, compact trend binning across long
histories, missed-day gaps, API failures, and corrupt history.
Run the repository's esprima syntax check and targeted desktop/phone visual checks
for changes to the display. Preserve the real portrait glyph budget.

If an Actions run fails, check token expiry, **Administration: read** access on
Chess-Review, the secret name, GitHub API availability, and archive validity.
For push failures, check Portfolio's Actions permissions/branch rules and other
workflow commits. Check for disabled schedules after 60 days without repository
activity. Rotate the secret before token expiry and inspect occasional run history.

References: [traffic API](https://docs.github.com/en/rest/metrics/traffic),
[traffic semantics](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository),
[scheduled workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule),
[Pages and bot commits](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
