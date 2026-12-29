# Visitor counter

The small "N visitors" line at the opening view. Code: `countVisit()`, `showVisits()`, `syncVisits()`
in `index.html`.

- **Service:** Abacus (https://abacus.jasoncameron.dev), free, no account, no key, no cookies.
  Counter: `julsgaard-dev/visitors`. The first real visit creates it.
- **What is counted:** browsers, once each. The first visit calls `/hit` and sets `pf_visited` in
  localStorage; later visits call `/get`. Clearing site data or using another device counts again, so
  the number is a good estimate of people, not an exact one.
- **What is not counted:** any host other than julsgaard.dev, and automated browsers.
- **Failure:** 8 s timeout, then the line stays hidden. Nothing else depends on it.
- **Limits:** the service is run by one person and the counter is open, so somebody could inflate it or
  it could disappear. It sees the same request data as any web server (IP address, browser).
- **Read the total:** open https://abacus.jasoncameron.dev/get/julsgaard-dev/visitors
- **Preview without counting:** `http://localhost:8123/?visits=1234`
