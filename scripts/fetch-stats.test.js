'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const { sameStats } = require('./fetch-stats');

const previous = {
  generatedAt: '2026-12-20T23:46:01Z',
  commits: { today: 0 },
  calendar: [{ date: '2026-12-21', count: 0 }],
  repos: {
    mostRecent: { name: 'Portfolio', pushedAt: '2026-12-20T20:27:21Z' },
    featured: [{ name: 'Chess-Review', stars: 2, pushedAt: '2026-12-19T13:00:00Z' }],
  },
};

test('a later check and bot push leave the published snapshot alone', () => {
  const next = structuredClone(previous);
  next.generatedAt = '2026-12-21T03:58:46Z';
  assert.ok(sameStats(previous, next));
  next.repos.mostRecent.pushedAt = '2026-12-20T23:46:06Z';
  next.repos.featured[0].pushedAt = '2026-12-21T01:00:00Z';
  assert.ok(sameStats(previous, next));
  assert.notEqual(next.generatedAt, previous.generatedAt);
});

test('a calendar rollover, commit, new latest repository or star still publishes', () => {
  for (const change of [
    next => { next.calendar[0].date = '2026-12-22'; },
    next => { next.commits.today++; },
    next => { next.repos.mostRecent.name = 'Chess-Review'; },
    next => { next.repos.featured[0].stars++; },
  ]) {
    const next = structuredClone(previous);
    change(next);
    assert.equal(sameStats(previous, next), false);
  }
});
