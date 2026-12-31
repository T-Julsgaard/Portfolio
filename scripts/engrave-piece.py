"""Write Thomas's own piece as sheet music: audio/wildfire-reverie-sheet.json.

    python scripts/engrave-piece.py

What is written is in reverie_score.py, the pen in reverie_pen.py. Here the bars are checked against
the notes of the recording (audio/wildfire-reverie.json), one by one, and laid out on pages.
All sizes are in staff spaces. See docs/facets.md, "The sheet music".
"""
import bisect, json, random, re, sys
from math import hypot
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reverie_pen import glyphs, nib, text
from reverie_score import BARS, DYNAMICS, HAIRPINS, SLURS, WORDS

AUDIO = Path(__file__).resolve().parent.parent / "audio"
LETTER = dict(c=0, d=1, e=2, f=3, g=4, a=5, b=6)
SEMI = (0, 2, 4, 5, 7, 9, 11)
GLYPHS = glyphs()
PAGE = 124, 60, (4.6, 2.2)       # width, height, margins left (outside the brace) and right
LINES = [[4, 4]] * 8              # bars to a system, systems to a page



# ---------------------------------------------------------------- the notes

class Pitch:
    def __init__(s, name):
        m = re.fullmatch(r"(\^?)([a-g])(#|b)?(\d)", name)
        s.tied, s.acc = bool(m[1]), {"#": 1, "b": -1, None: 0}[m[3]]
        s.dia = LETTER[m[2]] + 7 * int(m[4])
        s.midi = SEMI[LETTER[m[2]]] + s.acc + 12 * (int(m[4]) + 1)


class Event:
    def __init__(s, bar, at, dur, kind, pitches, tie=False, roll=False):
        s.bar, s.at, s.dur, s.kind, s.p, s.tie, s.roll = bar, at, dur, kind, pitches, tie, roll
        s.first = True   # not the continuation of a tie
        s.stem_only = False


def pieces(at, dur):
    """How a length is written in 12/8: nothing hides the beat."""
    out = []
    while dur > 1e-6:
        if at % 3 == 0:
            d = 6 if at % 6 == 0 and dur >= 6 else 3 if dur >= 3 else dur
        elif at % 1:
            d = min(dur, 1)
        else:
            d = min(dur, 3 - at % 3)
        out.append((at, d)); at += d; dur -= d
    return out


def voice(bar, line):
    at, out = 0, []
    for tok in line.split():
        body, _, d = tok.partition(":")
        tie = tok.endswith("~")
        dur = float(d.rstrip("~") or 1) if d else 1.0
        body = body.rstrip("~")
        roll, body = body.startswith("%"), body.lstrip("%")
        P = [] if body in "rs" else [Pitch(q) for q in body.split("+")]
        cut = [(at, dur)] if body in "rs" else pieces(at, dur)
        for i, (a, l) in enumerate(cut):
            e = Event(bar, a, l, body if body in "rs" else "n", P, tie or i < len(cut) - 1, roll and not i)
            e.first = i == 0
            out.append(e)
        at += dur
    assert abs(at - 12) < 1e-6, f"bar {bar}: {line} is {at} eighths long"
    return out


def melody(bar, lower, beats):
    """The first note of a beat sung: the same head, a second stem, a dotted quarter."""
    top = {e.at: e for e in lower if e.kind == "n"}
    out = []
    for b in (0, 3, 6, 9):
        if str(b) in beats:
            p = max(top[b].p, key=lambda q: q.midi)
            e = Event(bar, b, 3.0, "n", [p]); e.stem_only = True
        else:
            e = Event(bar, b, 3.0, "s", [])
        out.append(e)
    return out


def read():
    score = {}
    for bar in range(1, 65):
        B = BARS[bar]
        low, lowl = voice(bar, B["R"]), voice(bar, B["L"])
        up = voice(bar, B["R1"]) if "R1" in B else melody(bar, low, B["mel"]) if "mel" in B else None
        if up and "R1" in B:  # a note both voices have is one note
            have = {(e.at, p.dia) for e in low for p in e.p}
            for e in up:
                if e.kind == "n" and all((e.at, p.dia) in have for p in e.p): e.stem_only = True
        score[bar] = dict(R=(up, low), L=(voice(bar, B["L1"]) if "L1" in B else None, lowl))
    return score


def match(score, data):
    """Every written note is one played note, and the other way round. -> {(bar, at, staff, midi): index}"""
    beats = data["beats"]

    def place(t):
        i = min(max(0, bisect.bisect_right(beats, t + 1e-6) - 1), len(beats) - 2)
        return (i + (t - beats[i]) / (beats[i + 1] - beats[i])) * 3
    written = {}
    for bar, S in score.items():
        for staff in "RL":
            for v in S[staff]:
                for e in v or ():
                    for p in e.p:
                        if e.first and not p.tied: written[(bar, e.at, staff, p.midi)] = None
    for i, (ms, key, _, _, hand) in enumerate(data["notes"]):
        at = place(ms / 1000)
        near = [k for k, v in written.items() if v is None and k[3] == key and k[2] == "LR"[hand] and abs((k[0] - 1) * 12 + k[1] - at) < 0.62]
        if not near: sys.exit(f"played but not written: {key} at {ms} ms, bar {int(at // 12) + 1}")
        written[min(near, key=lambda k: abs((k[0] - 1) * 12 + k[1] - at))] = i
    left = [k for k, v in written.items() if v is None]
    if left: sys.exit(f"written but not played: {left[:5]}")
    return written


# ---------------------------------------------------------------- the page

class Sheet:
    """What stands on one page: ruled lines, ink, and where each played note is."""
    def __init__(s):
        s.rule, s.ink, s.signs, s.notes = [], [], [], []


class Layer:
    """One staff of a system while it is being written. y is measured from its top line."""
    def __init__(s):
        s.ink, s.signs, s.rule, s.notes, s.box = [], [], [], [], []

    def block(s, x0, x1, y0, y1): s.box.append((x0, x1, y0, y1))

    def top(s, x0, x1, none=0.0): return min([b[2] for b in s.box if b[0] < x1 and b[1] > x0] + [none])

    def low(s, x0, x1, none=4.0): return max([b[3] for b in s.box if b[0] < x1 and b[1] > x0] + [none])

    def poly(s, P): s.ink.append(P)

    def sign(s, g, x, y, box=None):
        s.signs.append((g, x, y))
        if box: s.block(x + box[0], x + box[1], y + box[2], y + box[3])


rnd = random.Random(7)
wob = lambda a: rnd.uniform(-a, a)
ACC = {1: "#", -1: "b", 0: "n"}
CLEF = {"G": 38, "F": 26}  # the note on the top line


def hand_line(x0, y0, x1, y1, w0, w1=None):
    """A line drawn along a ruler, a little stronger where the pen starts."""
    w1 = w0 if w1 is None else w1
    d = hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / d, (x1 - x0) / d
    mx, my, wm = (x0 + x1) / 2 + nx * wob(0.02), (y0 + y1) / 2 + ny * wob(0.02), (w0 + w1) / 2 * (1 + wob(0.08))
    return [(x0 + nx * w0, y0 + ny * w0), (mx + nx * wm, my + ny * wm), (x1 + nx * w1, y1 + ny * w1),
            (x1 - nx * w1, y1 - ny * w1), (mx - nx * wm, my - ny * wm), (x0 - nx * w0, y0 - ny * w0)]


def bow(p0, c0, c1, p1, mid, end=0.035):
    """A slur or a tie: thin, full in the middle, thin."""
    up, dn, n = [], [], max(10, int(hypot(p1[0] - p0[0], p1[1] - p0[1]) * 1.2))
    n = min(n, 48)
    for i in range(n + 1):
        t = i / n; a, b, c, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
        x, y = a * p0[0] + b * c0[0] + c * c1[0] + d * p1[0], a * p0[1] + b * c0[1] + c * c1[1] + d * p1[1]
        w = end + (mid - end) * (4 * t * (1 - t)) ** 0.8
        up.append((x, y - w)); dn.append((x, y + w))
    return up + dn[::-1]


HEAD = 0.62       # half a notehead
GAP = {0.5: 1.95, 1: 2.3, 1.5: 2.7, 2: 3.0, 2.5: 3.3, 3: 3.5}


class System:
    def __init__(s, bars, score, index, first, last, opening):
        s.bars, s.score, s.index, s.first, s.last, s.opening = bars, score, index, first, last, opening
        s.R, s.L = Layer(), Layer()

    # ---- across ----
    def measure(s, clefs, carry):
        """Columns of every bar with the room they need. clefs: right-hand clef per bar; carry: accidentals of the bar before."""
        s.cols = []
        s.acc = {}
        for bar in s.bars:
            S, at = s.score[bar], {}
            for staff in "RL":
                state, before = {}, carry.get((bar - 1, staff), {})
                top = CLEF[clefs[bar]] if staff == "R" else CLEF["F"]
                evs = sorted([(e.at, e) for v in S[staff] for e in v or () if e.kind != "s"], key=lambda q: q[0])
                beat = {}
                for t, e in evs:
                    if e.kind == "n" and e.dur < 2: beat.setdefault((id(S[staff][0]) if e in (S[staff][0] or ()) else 0, t // 3), []).append(t)
                lone = {q[0] for q in beat.values() if len(q) == 1}  # these carry a flag
                for t, e in evs:
                    c = at.setdefault(t, [HEAD, HEAD + 0.1])
                    if e.kind == "r": continue
                    for p in e.p:
                        y = (top - p.dia) / 2
                        if y <= -1 or y >= 5: c[0] = max(c[0], 0.95); c[1] = max(c[1], 0.95)
                        if e.dur in (3, 6): c[1] = max(c[1], 1.45)
                        if (staff, t, p.dia) in s.acc.get(bar, {}): continue
                        if not e.first or p.tied: continue
                        had = state.get(p.dia)
                        need = p.acc != (had if had is not None else 0) or (had is None and p.acc == 0 and before.get(p.dia, 0) != 0)
                        if need:
                            s.acc.setdefault(bar, {})[(staff, t, p.dia)] = p.acc
                            c[0] = max(c[0], 1.95 if p.acc else 1.75)
                        state[p.dia] = p.acc
                    if e.roll: c[0] = max(c[0], 2.3)
                    if e.dur < 2 and e.at in lone: c[1] = max(c[1], 1.25)
                carry[(bar, staff)] = state
            ts = sorted(at)
            row, w = [], 0
            for i, t in enumerate(ts):
                if i == 0: x = max(1.35, at[t][0] + 0.55)
                else:
                    g = t - ts[i - 1]
                    x = row[-1][1] + max(GAP.get(g, 2.3 + 0.55 * (g - 1)), at[ts[i - 1]][1] + at[t][0] + 0.22)
                row.append((t, x))
            w = row[-1][1] + max(1.9, GAP.get(min(3, 12 - ts[-1]), 3) * 0.86)
            s.cols.append((bar, row, w))
        return sum(c[2] for c in s.cols)

    def head_room(s): return 9.2 if s.first else 5.6

    def place(s, x0, x1, clefs, change):
        """Give the columns their x between the clef and the end of the line."""
        s.x0, s.x1 = x0, x1
        small = {b for b in s.bars[1:] if change.get(b)}  # a new clef before the bar line
        after = change.get(s.bars[-1] + 1)
        room = x1 - x0 - s.head_room() - 2.5 * len(small) - (2.6 if after else 0)
        k = room / sum(c[2] for c in s.cols)
        s.stretch = k
        x, s.xs, s.lines, s.small = x0 + s.head_room(), {}, [], []
        for bar, row, w in s.cols:
            if bar in small: s.small.append((bar, x + 0.6)); x += 2.5
            if bar != s.bars[0]: s.lines.append(x)
            for t, dx in row: s.xs[(bar, t)] = x + dx * (k if k < 1 else 1 + (k - 1) * 0.97)
            x += w * k
        if after: s.small.append((s.bars[-1] + 1, x + 0.6))
        s.lines.append(x1)

    # ---- one staff ----
    def staff(s, name, clefs, change):
        L = s.R if name == "R" else s.L
        for i in range(5): L.rule.append((s.x0, s.x1, i))
        c = clefs[s.bars[0]] if name == "R" else "F"
        L.sign(c, s.x0 + 2.35, 3 if c == "G" else 1, (-1.4, 1.6, -4.6 if c == "G" else -1.1, 2.7))
        if s.first:
            L.sign("t1", s.x0 + 5.35, 1); L.sign("t2", s.x0 + 6.45, 1); L.sign("t8", s.x0 + 6.0, 3)
        if name == "R":
            for bar, x in s.small: L.sign(change[bar] + "s", x + 0.35, 3 if change[bar] == "G" else 1, (-1, 1.2, -3.2 if change[bar] == "G" else -1, 2))
        for bar in s.bars:
            top = CLEF[clefs[bar]] if name == "R" else CLEF["F"]
            up, low = s.score[bar][name]
            seen, lines = {}, set()
            for t, e in [(e.at, e) for v in (up, low) for e in v or () if e.kind == "n"]:
                x = s.xs[(bar, t)]
                for p in e.p:
                    y = (top - p.dia) / 2
                    key = (t, p.dia)
                    if key not in seen:
                        seen[key] = True
                        jy = wob(0.03)
                        L.sign(("h" if e.dur >= 6 else "n") + str(rnd.randrange(4)), x, y + jy, (-0.72, 0.72, -0.52, 0.52))
                        n = s.index.get((bar, t, name, p.midi)) if e.first and not p.tied else None
                        if n is not None: L.notes.append((n, x, y))
                        a = s.acc.get(bar, {}).get((name, t, p.dia))
                        if a is not None: L.sign(ACC[a], x - 1.32, y, (-0.5, 0.5, -1.7 if a < 0 else -1.4, 1.4 if a >= 0 else 0.7))
                        for q in range(-1, int(y - 0.01) - 1, -1) if y <= -1 else ():
                            if q >= y - 0.01: lines.add((x, q))
                        for q in range(5, int(y + 0.01) + 1): lines.add((x, q))
                    if e.dur in (3, 6, 1.5):
                        L.sign("dot", x + 1.18, y - (0.5 if p.dia % 2 == top % 2 else 0) + wob(0.03), (-0.2, 0.2, -0.2, 0.2))
                if e.roll:
                    ys = [(top - p.dia) / 2 for p in e.p]; a, b = min(ys) - 0.7, max(ys) + 0.7
                    P, y, k = [], a, 1
                    while y < b + 0.2: P.append((x - 1.75 + 0.17 * k, y)); y += 0.42; k = -k
                    L.poly(nib(P, 0.12, 0.05, -30)); L.block(x - 2, x - 1.5, a, b)
            for x, q in lines:
                L.poly(hand_line(x - 1.0, q + wob(0.02), x + 1.0, q + wob(0.03), 0.075, 0.06)); L.block(x - 1, x + 1, q - 0.1, q + 0.1)
            for v, side in ((up, -1), (low, 1 if up else 0)):
                if v: s.voice(L, bar, v, side, top, up if v is low else low)
        for a in s.ties(name, clefs): L.poly(a)

    def voice(s, L, bar, v, side, top, other):
        Y = lambda e: sorted((top - p.dia) / 2 for p in e.p)
        for b in range(0, 12, 3):
            group = [e for e in v if b <= e.at < b + 3]
            full = other and any(e.kind != "s" and e.at < b + 3 and e.at + e.dur > b for e in other)
            for e in group:
                if e.kind == "r":
                    x, y = s.xs[(bar, e.at)], 2 if not full else 1 if side < 0 else 2.5
                    L.sign("r1" if e.dur == 1 else "r2", x, y, (-0.6, 0.6, -1.5, 1.5))
                    if e.dur == 3: L.sign("dot", x + 0.95, y - 0.5)
            run = []
            for e in group + [None]:
                if e is not None and e.kind == "n" and e.dur < 2: run.append(e); continue
                if run: s.stems(L, bar, run, side if full else 0, Y)
                run = []
                if e is not None and e.kind == "n" and e.dur <= 6: s.stems(L, bar, [e], side if full else 0, Y)

    def stems(s, L, bar, run, side, Y):
        ys = [Y(e) for e in run]
        if not side:
            hi, lo = min(y[0] for y in ys), max(y[-1] for y in ys)
            side = 1 if 2 - hi >= lo - 2 else -1
        xs = [s.xs[(bar, e.at)] + (HEAD - 0.03 if side < 0 else -HEAD + 0.03) for e in run]
        near = [y[0] if side < 0 else y[-1] for y in ys]   # the head next to the beam
        far = [y[-1] if side < 0 else y[0] for y in ys]
        fast = min(e.dur for e in run) < 1
        ledger = min(near) <= -1 if side < 0 else max(near) >= 5
        want, least = (2.9 if ledger else 3.25) + (0.5 if fast else 0), 2.5 + (0.6 if fast and len(run) > 1 else 0)
        for e, ss in zip(run, [side] * len(run)): e.side = ss
        if len(run) == 1:
            e, x = run[0], xs[0]
            tip = near[0] + side * want
            if side < 0 and near[0] > 5: tip = min(tip, 2.0)
            if side > 0 and near[0] < -1: tip = max(tip, 2.0)
            lean = wob(0.05)
            L.poly(hand_line(x, far[0] - side * 0.12 * -1, x + lean, tip, 0.062, 0.055))
            L.block(x - 0.12, x + 0.12, min(far[0], tip), max(far[0], tip)); e.tip = (x, tip)
            if e.dur < 2:
                L.sign("fu" if side < 0 else "fd", x + lean - 0.03, tip, (0, 0.95, 0 if side < 0 else -2.6, 2.6 if side < 0 else 0))
                if e.dur < 1: L.sign("fu" if side < 0 else "fd", x + lean - 0.03, tip - side * 0.8)
            return
        a, z = near[0], near[-1]
        span = xs[-1] - xs[0]
        rise = max(-1.0, min(1.0, (z - a) * 0.34))
        inner = near[1:-1]
        if inner and ((side < 0 and min(inner) < min(a, z)) or (side > 0 and max(inner) > max(a, z))): rise *= 0.25
        line = lambda x: rise * (x - xs[0]) / span
        reach = [y + side * want - line(x) for x, y in zip(xs, near)]
        base = sum(reach) / len(reach)
        lim = [y + side * least - line(x) for x, y in zip(xs, near)]
        base = min([base] + lim) if side < 0 else max([base] + lim)
        if side < 0 and min(near) > 4.8: base = min(base, 2.2)
        if side > 0 and max(near) < -0.8: base = max(base, 1.8)
        by = lambda x: base + line(x)
        th = 0.25
        jig = [wob(0.035) for _ in range(4)]
        beam = lambda xa, xb, o: L.poly([(xa - 0.06, by(xa) + o - th + jig[0]), ((xa + xb) / 2, (by(xa) + by(xb)) / 2 + o - th - 0.03), (xb + 0.06, by(xb) + o - th + jig[1]),
                                         (xb + 0.06, by(xb) + o + th + jig[2]), ((xa + xb) / 2, (by(xa) + by(xb)) / 2 + o + th + 0.02), (xa - 0.06, by(xa) + o + th + jig[3])])
        beam(xs[0], xs[-1], 0)
        for i, (e, x) in enumerate(zip(run, xs)):
            L.poly(hand_line(x + wob(0.03), far[i] + side * 0.12, x, by(x), 0.06, 0.055))
            L.block(x - 0.12, x + 0.12, min(far[i], by(x)), max(far[i], by(x))); e.tip = (x, by(x))
        for i in range(len(run) - 1):
            m0, m1 = by(xs[i]), by(xs[i + 1]); L.block(xs[i], xs[i + 1], min(m0, m1) - th, max(m0, m1) + th)
        i = 0
        while i < len(run):  # the second beam of sixteenths
            if run[i].dur >= 1: i += 1; continue
            j = i
            while j + 1 < len(run) and run[j + 1].dur < 1: j += 1
            if j > i: beam(xs[i], xs[j], -side * 0.78)
            elif i + 1 < len(run): beam(xs[i], xs[i] + 1.05, -side * 0.78)
            else: beam(xs[i] - 1.05, xs[i], -side * 0.78)
            i = j + 1

    def ties(s, name, clefs):
        out = []
        for vi in (0, 1):
            seq = [(bar, e) for bar in s.bars for e in s.score[bar][name][vi] or ()]
            for i, (bar, e) in enumerate(seq):
                if e.kind != "n": continue
                top = CLEF[clefs[bar]] if name == "R" else CLEF["F"]
                two = s.score[bar][name][0] is not None
                x = s.xs[(bar, e.at)]
                for q, p in enumerate(e.p):
                    y = (top - p.dia) / 2
                    d = (-1 if vi == 0 else 1) if two else (1 if getattr(e, "side", 1) < 0 else -1)
                    if len(e.p) > 1 and not two: d = 1 if q == 0 else -1 if q == len(e.p) - 1 else d
                    elif len(e.p) > 1: d = 1 if p is min(e.p, key=lambda r: r.midi) else -1
                    y0 = y + d * 0.42
                    nxt = seq[i + 1] if i + 1 < len(seq) else None
                    if e.tie and nxt and (nxt[1].first is False or any(r.tied and r.dia == p.dia for r in nxt[1].p)):
                        x1 = s.xs[(nxt[0], nxt[1].at)]
                    elif e.tie and not nxt: x1 = s.x1 + 0.4
                    else: x1 = None
                    if x1 is not None:
                        a, b = x + 0.62 + (0.75 if e.dur in (3, 6) else 0), x1 - 0.72
                        if b - a < 0.9: a = x + 0.45; b = x1 - 0.45; y0 = y + d * 0.62
                        h = d * min(0.85, 0.34 + 0.06 * (b - a)); w = b - a
                        out.append(bow((a, y0), (a + w * .25, y0 + h), (b - w * .25, y0 + h), (b, y0), 0.12))
                    if i == 0 and (p.tied and bar == s.bars[0]):
                        a, b = x - 2.6, x - 0.72; h = d * 0.4
                        out.append(bow((a, y0), (a + .5, y0 + h), (b - .5, y0 + h), (b, y0), 0.12))
        return out

    # ---- around the staves ----
    def slur(s, sl):
        b0, t0, b1, t1 = sl
        if b1 < s.bars[0] or b0 > s.bars[-1]: return
        L = s.R
        key = lambda b, t: min((k for k in s.xs if k[0] == b), key=lambda k: abs(k[1] - t))
        starts, ends = b0 >= s.bars[0], b1 <= s.bars[-1]
        xa = s.xs[key(b0, t0)] + 0.1 if starts else s.x0 + s.head_room() - 1.2
        xb = s.xs[key(b1, t1)] + 0.1 if ends else s.x1 + 0.1
        near = lambda x, w=0.8: L.top(x - w, x + w, 1.0) - 0.55
        ya = near(xa) if starts else min(-0.6, near(xa + 1.4, 2))
        yb = near(xb) if ends else min(-0.6, near(xb - 1.4, 2))
        if not starts: ya = min(ya, yb + 1)
        n, w = 40, xb - xa
        sky = [(i / n, L.top(xa + w * i / n - 0.3, xa + w * i / n + 0.3, 1.0) - 0.45) for i in range(2, n - 1)]
        best = None
        for lift in [0.0, 0.4, 0.8, 1.2, 1.7, 2.3, 3.0]:
            h = min(0.9 + w * 0.018, 1.7)
            while h < 7:
                y0, y1 = ya - lift * (0.4 if ya < yb else 1), yb - lift * (1 if ya < yb else 0.4)
                q = 0.16 if w > 20 else 0.24
                c0, c1 = (xa + w * q, y0 - h * 1.33), (xb - w * q, y1 - h * 1.33)

                def at(x):  # the curve's height over x
                    lo, hi = 0, 1
                    for _ in range(18):
                        t = (lo + hi) / 2; X = (1 - t) ** 3 * xa + 3 * t * (1 - t) ** 2 * c0[0] + 3 * t * t * (1 - t) * c1[0] + t ** 3 * xb
                        if X < x: lo = t
                        else: hi = t
                    return (1 - t) ** 3 * y0 + 3 * t * (1 - t) ** 2 * c0[1] + 3 * t * t * (1 - t) * c1[1] + t ** 3 * y1
                if all(at(xa + w * u) <= sy for u, sy in sky): break
                h += 0.15
            cost = h * 1.0 + lift * 0.9
            if h < 7 and (best is None or cost < best[0]): best = (cost, (xa, y0), c0, c1, (xb, y1), at)
        if not best: return
        _, p0, c0, c1, p1, at = best
        L.poly(bow(p0, c0, c1, p1, 0.17))
        for i in range(n):
            x = xa + w * (i + .5) / n; y = at(x); L.block(x - w / n / 2, x + w / n / 2, y - 0.2, y + 0.2)

    def words(s):
        L = s.R
        if s.bars[0] > 1:  # the number of the first bar, small, over the clef
            P, w = text(str(s.bars[0]), 0.85, weight=0.10)
            x, y = s.x0 + 0.2, L.top(s.x0, s.x0 + 3.8, 0) - 0.55
            for p in P: L.poly([(x + a, y + b) for a, b in p])
            L.block(x, x + w, y - 1.3, y)
        for bar, at, t, speed in WORDS:
            if bar not in s.bars: continue
            k = min((q for q in s.xs if q[0] == bar), key=lambda q: abs(q[1] - at))
            size = 1.0 if t in ("rit.",) else 1.32
            P, w = text(t, size)
            x = s.xs[k] - 0.7
            if at == 0 and bar == s.bars[0]: x = s.x0 + (4.6 if s.first else 4.4)
            if speed: w2 = w + 1.2; Q, q = text(f"= {speed}", 0.92); full = w2 + 2.0 + q
            else: full = w
            x = min(x, s.x1 - full)
            y = min(L.top(x - 0.5, x + full + 0.5, 0) - 0.9, -1.8)
            for p in P: L.poly([(x + a, y + b) for a, b in p])
            if speed:
                hx = x + w2 + 0.5
                sc = lambda pts, X, Y, z: [(X + a * z, Y + b * z) for a, b in pts]
                L.poly(sc(GLYPHS["n1"][0], hx, y - 0.32, 0.72)); L.poly(hand_line(hx + 0.42, y - 0.40, hx + 0.44, y - 2.35, 0.05)); L.poly(sc(GLYPHS["dot"][0], hx + 0.86, y - 0.36, 0.8))
                for p in Q: L.poly([(hx + 1.35 + a, y + b) for a, b in p])
            L.block(x, x + full, y - 2.2, y + (0.95 if any(c in t for c in "pg") else 0.1))

    def join(s):
        """How far apart the staves have to be, with room for what stands between them."""
        need, n = 5.2, 160
        marks = []
        for bar, at, g in DYNAMICS:
            if bar in s.bars:
                x = s.xs[min((q for q in s.xs if q[0] == bar), key=lambda q: abs(q[1] - at))]
                marks.append((x - 1.3, x + 1.3, 2.7, g))
        for b0, t0, b1, t1, way in HAIRPINS:
            if b1 < s.bars[0] or b0 > s.bars[-1]: continue
            xa = s.xs[min((q for q in s.xs if q[0] == b0), key=lambda q: abs(q[1] - t0))] if b0 >= s.bars[0] else s.x0 + s.head_room() - 1
            xb = s.xs[min((q for q in s.xs if q[0] == b1), key=lambda q: abs(q[1] - t1))] + 1 if b1 <= s.bars[-1] else s.x1 - 0.6
            marks.append((xa, xb, 1.7, (way, b0 >= s.bars[0], b1 <= s.bars[-1])))
        w = (s.x1 - s.x0) / n
        for i in range(n):
            x = s.x0 + w * i
            need = max(need, s.R.low(x - 0.3, x + w + 0.3) - 4 - s.L.top(x - 0.3, x + w + 0.3) + 0.7)
        for x0, x1, h, _ in marks:
            if x1 - x0 < 4: need = max(need, s.R.low(x0, x1) - 4 - s.L.top(x0, x1) + h + 0.3)
            else:
                m = 12  # a hairpin may follow the notes a little, but stays straight
                lo = max(s.R.low(x0 + (x1 - x0) * i / m, x0 + (x1 - x0) * (i + 1) / m) for i in range(m)); hi = min(s.L.top(x0 + (x1 - x0) * i / m, x0 + (x1 - x0) * (i + 1) / m) for i in range(m))
                need = max(need, min(lo - 4 - hi + h + 0.3, 11.5))
        s.gap = need
        s.marks = marks
        s.dy = 4 + need  # from the top line of the right hand to that of the left

    def between(s):
        for x0, x1, h, g in s.marks:
            lo, hi = s.R.low(x0, x1) , s.dy + s.L.top(x0, x1)
            y = (lo + hi) / 2
            if isinstance(g, str): s.R.sign(g, (x0 + x1) / 2 + 0.4, y + 0.45); continue
            way, a, b = g
            o0, o1 = (0.10 if a else 0.35, 0.72) if way > 0 else (0.72, 0.10 if b else 0.35)
            for k in (-1, 1): s.R.poly(hand_line(x0, y + k * o0, x1, y + k * o1, 0.06, 0.055))

    def extent(s):
        t = min([b[2] for b in s.R.box] + [-1.2]); b = s.dy + max([b[3] for b in s.L.box] + [4.4])
        return t, b

    def under(s, t, air=1.5):
        """How far below this system the next one has to begin."""
        n, w, d = 90, s.x1 / 90, 0
        for i in range(n):
            a, b = w * i - 0.5, w * (i + 1) + 0.5
            d = max(d, s.dy + s.L.low(a, b, 4.3) - t.R.top(a, b, -0.4) + air)
        return d

    def onto(s, page, y0):
        for L, dy in ((s.R, y0), (s.L, y0 + s.dy)):
            page.ink += [[(x, y + dy) for x, y in p] for p in L.ink]
            page.signs += [(g, x, y + dy) for g, x, y in L.signs]
            page.rule += [(a, b, y + dy) for a, b, y in L.rule]
            page.notes += [(n, x, y + dy) for n, x, y in L.notes]
        a, b = y0, y0 + s.dy + 4
        page.rule.append(("v", s.x0, a, b))
        for x in s.lines[:-1] if s.last else s.lines: page.ink.append(hand_line(x + wob(0.04), a - 0.02, x + wob(0.04), b + 0.02, 0.07))
        if s.last: page.ink += [hand_line(s.x1 - 0.95, a, s.x1 - 0.95 + wob(0.03), b, 0.07), hand_line(s.x1 - 0.2, a, s.x1 - 0.2, b, 0.24)]
        m, h = (a + b) / 2, (b - a) / 2
        X = s.x0 - 0.45
        for k in (-1, 1):  # the brace
            page.ink.append(nib([(X - 1.15, m), (X - 0.50, m + k * h * 0.12), (X - 0.62, m + k * h * 0.5), (X - 0.72, m + k * h * 0.78), (X - 0.05, m + k * h)], 0.20, 0.07, 0, lambda u: 0.45 + 1.1 * (4 * u * (1 - u)) ** 1.2))


# ---------------------------------------------------------------- the book

def book(score, index, data):
    w, h, margin = PAGE
    clefs, change, c = {}, {}, "G"
    for bar in range(1, 65):
        n = BARS[bar].get("clef", c)
        if n != c: change[bar] = n
        clefs[bar] = c = n
    pages, bar, carry, report = [], 1, {}, []
    for pi, page in enumerate(LINES):
        P, systems = Sheet(), []
        for n in page:
            bars = list(range(bar, bar + n)); bar += n
            s = System(bars, score, index, bars[0] == 1, bars[-1] == 64, False)
            s.measure(clefs, carry); s.place(margin[0], w - margin[1], clefs, change)
            s.staff("R", clefs, change); s.staff("L", clefs, change)
            if s.last:
                x = s.xs[(64, 9)]; s.R.sign("ferm", x, s.R.top(x - 1, x + 1) - 0.5, (-1.2, 1.2, -1.2, 0.2))
            for sl in SLURS: s.slur(sl)
            s.words(); s.join(); s.between()
            systems.append(s)
        head = 0
        if pi == 0:
            T, tw = text("Wildfire · Reverie", 2.2); C, cw = text("Thomas Julsgaard", 1.35)
            for p in T: P.ink.append([((w - tw) / 2 + a, 5.5 + b) for a, b in p])
            for p in C: P.ink.append([(w - margin[1] - cw - 0.5 + a, 4.3 + b) for a, b in p])
            head = 4.4
        # the systems move as close as their notes allow, not their highest and lowest ones; what is left over is shared out
        ext = [s.extent() for s in systems]
        ys = [0]
        for a, b in zip(systems, systems[1:]): ys.append(ys[-1] + a.under(b))
        top = P0 = -ext[0][0]
        if head: top = P0 = head - systems[0].R.top(w * 0.33, w, -1.2)  # the title stands beside the first words, not over them
        need = top + ys[-1] + ext[-1][1]
        free = h - need
        report.append((page, [round(s.stretch, 2) for s in systems], round(need, 1), round(free, 1), [round(s.gap, 1) for s in systems]))
        edge = min(free * 0.34, 4.0); mid = (free - 2 * edge) / max(1, len(systems) - 1)
        for i, (s, y) in enumerate(zip(systems, ys)): s.onto(P, P0 + edge + y + i * mid)
        first = sum(sum(q) for q in LINES[:pi]) + 1
        pages.append(dict(bar=first, at=round(data["beats"][(first - 1) * 4], 3), sheet=P))
    return pages, report


R = lambda v: round(v * 100)


def outline(polys, holes=False):
    """An SVG path. Every shape runs the same way round, or two that overlap would cut a hole in each other."""
    out = []
    for i, p in enumerate(polys):
        if (sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) > 0) == bool(holes and i): p = p[::-1]
        x, y = R(p[0][0]), R(p[0][1]); s = f"M{x} {y}l"; d = []
        for a, b in p[1:]:
            a, b = R(a), R(b)
            if (a, b) != (x, y): d.append(f"{a - x} {b - y}"); x, y = a, b
        out.append(s + " ".join(d) + "z")
    return "".join(out)


def pack(pages):
    out = []
    for p in pages:
        S = p["sheet"]
        rule = [[R(a), R(b), R(y)] for a, b, y in (r for r in S.rule if r[0] != "v")]
        signs = {}
        for g, x, y in S.signs: signs.setdefault(g, []).extend([R(x), R(y)])
        out.append(dict(bar=p["bar"], at=p["at"], rule=rule, bars=[[R(x), R(a), R(b)] for _, x, a, b in (r for r in S.rule if r[0] == "v")],
                        ink=outline(S.ink), signs=signs, notes=[v for n, x, y in sorted(S.notes) for v in (n, R(x), R(y))]))
    return dict(w=PAGE[0], h=PAGE[1], pages=out)


def main():
    data = json.loads((AUDIO / "wildfire-reverie.json").read_text(encoding="utf-8"))
    score = read()
    pages, report = book(score, match(score, data), data)
    assert sorted(n for p in pages for n, _, _ in p["sheet"].notes) == list(range(len(data["notes"])))
    for r in report: print("bars %s  stretched %s  needs %s, free %s  staves apart %s" % r)
    out = dict(glyphs={k: outline(v, k[0] == "h") for k, v in GLYPHS.items()}, **pack(pages))
    f = AUDIO / "wildfire-reverie-sheet.json"
    f.write_text(json.dumps(out, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(data['notes'])} notes played, all of them written; {f.stat().st_size // 1024} KB -> {f.name}")


if __name__ == "__main__":
    main()
