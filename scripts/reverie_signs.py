"""The signs of the sheet music: plain shapes drawn with one line width, and numbers in EB Garamond.

A sign is a list of outlines around its own origin. Units are staff spaces, y points down.
"""
from math import cos, sin, pi, hypot
from pathlib import Path

FONT = Path(__file__).resolve().parent.parent / "fonts" / "EBGaramond-Regular.ttf"


def curve(P, step=0.06):
    """A smooth line through the points (Catmull-Rom, centripetal)."""
    if len(P) == 2: return [tuple(P[0]), tuple(P[1])]
    Q = [(2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1])] + list(P) + [(2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]
    out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1:i + 3]
        t = [0]
        for a, b in ((p0, p1), (p1, p2), (p2, p3)): t.append(t[-1] + max(1e-4, hypot(b[0] - a[0], b[1] - a[1])) ** 0.5)
        n = max(4, int(hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for j in range(n):
            u = t[1] + (t[2] - t[1]) * j / n
            L = lambda a, b, ta, tb: tuple(((tb - u) * a[k] + (u - ta) * b[k]) / (tb - ta) for k in (0, 1))
            A1, A2, A3 = L(p0, p1, t[0], t[1]), L(p1, p2, t[1], t[2]), L(p2, p3, t[2], t[3])
            out.append(L(L(A1, A2, t[0], t[2]), L(A2, A3, t[1], t[3]), t[1], t[2]))
    return out + [tuple(P[-1])]


def line(P, w, swell=None):
    """The outline of a line of width w with flat ends. swell(u): a factor on the width along the way."""
    C, left, right = curve(P), [], []
    for i, p in enumerate(C):
        q, r = C[max(0, i - 1)], C[min(len(C) - 1, i + 1)]
        d = hypot(r[0] - q[0], r[1] - q[1]) or 1
        k = w / 2 * (swell(i / (len(C) - 1)) if swell else 1)
        nx, ny = -(r[1] - q[1]) / d * k, (r[0] - q[0]) / d * k
        left.append((p[0] + nx, p[1] + ny)); right.append((p[0] - nx, p[1] - ny))
    return thin_out(left + right[::-1])


def thin_out(P, tol=0.006):
    """Leave out the points that change nothing."""
    def rdp(a, b):
        ax, ay = P[a]; bx, by = P[b]; L = hypot(bx - ax, by - ay) or 1e-9; best, at = 0, None
        for i in range(a + 1, b):
            d = abs((bx - ax) * (ay - P[i][1]) - (ax - P[i][0]) * (by - ay)) / L if L > 1e-6 else hypot(P[i][0] - ax, P[i][1] - ay)
            if d > best: best, at = d, i
        return rdp(a, at) + rdp(at, b) if best > tol else [P[a]]
    h = len(P) // 2
    return rdp(0, h) + rdp(h, len(P) - 1) + [P[-1]]


def oval(rx, ry, ang=0, x=0, y=0, n=28):
    c, s = cos(ang * pi / 180), sin(ang * pi / 180)
    return [(x + rx * cos(t) * c - ry * sin(t) * s, y + rx * cos(t) * s + ry * sin(t) * c) for t in (2 * pi * i / n for i in range(n))]


def letters(chars, high, bold=0):
    """Letters of the typeface as outlines. high: the height of a capital, bold: how much ink is added all round. -> {char: outlines}, {char: advance}"""
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f = TTFont(FONT); gs, names = f.getGlyphSet(), f.getBestCmap()
    k = high / f["OS/2"].sCapHeight
    out = {}
    for ch in chars:
        pen = DecomposingRecordingPen(gs); gs[names[ord(ch)]].draw(pen); shapes = []
        for op, a in pen.value:
            if op == "moveTo": shapes.append([a[0]])
            elif op == "lineTo": shapes[-1].append(a[0])
            elif op == "qCurveTo":  # the points between two control points are implied
                on = [((a[i][0] + a[i + 1][0]) / 2, (a[i][1] + a[i + 1][1]) / 2) for i in range(len(a) - 2)] + [a[-1]]
                for c, e in zip(a, on):
                    s = shapes[-1][-1]
                    shapes[-1] += [((1 - t) ** 2 * s[0] + 2 * t * (1 - t) * c[0] + t * t * e[0], (1 - t) ** 2 * s[1] + 2 * t * (1 - t) * c[1] + t * t * e[1]) for t in (.25, .5, .75, 1)]
        out[ch] = [fatter([(x * k, -y * k) for x, y in s], bold) for s in shapes]
    return out, {ch: gs[names[ord(ch)]].width * k for ch in chars}


def fatter(P, d):
    """Moves an outline away from its ink. The ink lies to the right of the way it is drawn, in holes as well."""
    P = [p for i, p in enumerate(P) if hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1]) > 1e-4]; out = []
    for i, p in enumerate(P):
        a, b = P[i - 1], P[(i + 1) % len(P)]
        n = [((q[1] - o[1]) / h, -(q[0] - o[0]) / h) for o, q, h in ((a, p, hypot(p[0] - a[0], p[1] - a[1])), (p, b, hypot(b[0] - p[0], b[1] - p[1])))]
        m = (n[0][0] + n[1][0], n[0][1] + n[1][1]); f = d / max(0.5, (m[0] ** 2 + m[1] ** 2) / 2)
        out.append((p[0] + m[0] * f, p[1] + m[1] * f))
    return out


SMALL, TEMPO, TIME = 1.55, 1.75, 1.96    # capital heights: bar numbers, tempo, time signature
ADVANCE = {}


def signs():
    G = {}
    G["n"] = [oval(0.66, 0.46, -22)]
    G["h"] = [oval(0.68, 0.48, -22), oval(0.54, 0.27, -34)[::-1]]
    G["dot"] = [oval(0.19, 0.19, n=16)]
    bend = lambda u: 0.86 + 0.42 * sin(pi * min(1, u / 0.62)) ** 2
    G["G"] = [line([(0.10, 0.50), (-0.42, 0.28), (-0.44, -0.38), (0.10, -0.80), (0.80, -0.52), (1.02, 0.18), (0.62, 0.88), (-0.10, 1.10), (-0.88, 0.74), (-1.22, 0.0), (-1.06, -0.84), (-0.50, -1.62), (0.18, -2.38),
                    (0.56, -3.20), (0.54, -3.98), (0.28, -4.34), (-0.06, -4.02), (-0.16, -3.20), (0.02, -1.80), (0.30, 0.10), (0.48, 1.46), (0.42, 2.20), (0.04, 2.56), (-0.40, 2.40)], 0.25, bend), oval(0.27, 0.27, 0, -0.44, 2.18)]
    G["F"] = [line([(-0.72, 0.02), (-0.70, -0.52), (-0.20, -0.95), (0.42, -0.84), (0.80, -0.22), (0.68, 0.66), (0.10, 1.52), (-0.86, 2.18)], 0.25, lambda u: 0.9 + 0.5 * sin(pi * u) ** 2 - 0.25 * u),
              oval(0.28, 0.28, 0, -0.52, 0.02), oval(0.17, 0.17, 0, 1.36, -0.50, 14), oval(0.17, 0.17, 0, 1.36, 0.50, 14)]
    for k in "GF": G[k + "s"] = [[(x * 0.72, y * 0.72) for x, y in p] for p in G[k]]  # the small clef of a change
    bar = lambda x0, x1, y0, y1, h: [(x0, y0 - h), (x1, y1 - h), (x1, y1 + h), (x0, y0 + h)]
    post = lambda x, y0, y1, w=0.06: [(x - w, y0), (x + w, y0), (x + w, y1), (x - w, y1)]
    G["#"] = [post(-0.21, -1.26, 1.42), post(0.21, -1.42, 1.26), bar(-0.48, 0.48, -0.36, -0.64, 0.125), bar(-0.48, 0.48, 0.64, 0.36, 0.125)]
    G["b"] = [post(-0.32, -1.80, 0.66), line([(-0.32, -0.16), (0.00, -0.44), (0.32, -0.32), (0.30, 0.08), (-0.30, 0.60)], 0.17)]
    G["x"] = [post(-0.27, -1.42, 0.68), post(0.27, -0.68, 1.42), bar(-0.27, 0.27, -0.38, -0.56, 0.125), bar(-0.27, 0.27, 0.56, 0.38, 0.125)]
    G["r2"] = [[(-0.34, -1.40), (-0.10, -1.40), (0.36, -0.66), (0.08, -0.10), (0.46, 0.62), (0.22, 0.62), (-0.32, -0.14), (-0.02, -0.72)], line([(0.36, 0.60), (-0.06, 0.52), (-0.32, 0.76), (-0.20, 1.14), (0.08, 1.38)], 0.17)]
    G["r1"] = [oval(0.23, 0.23, 0, -0.28, -0.46, 18), line([(-0.30, -0.34), (0.02, -0.26), (0.46, -0.58)], 0.13), line([(0.46, -0.64), (0.02, 1.00)], 0.13)]
    G["fu"] = [[(-0.06, 0.0), (1.02, 0.86), (1.02, 1.32), (-0.06, 0.52)]]   # straight flags, like a beam that has been cut off
    G["fd"] = [[(x, -y) for x, y in p] for p in G["fu"]]
    G["q"] = [oval(0.48, 0.335, -22), post(0.42, -2.25, -0.12, 0.055), oval(0.15, 0.15, 0, 0.86, -0.02, 14)]
    for key, chars, high, bold in (("s", "0123456789", SMALL, 0.02), ("m", "0123456789=", TEMPO, 0.02), ("t", "128", TIME, 0.05)):
        shapes, wide = letters(chars, high, bold)
        G.update({key + c: v for c, v in shapes.items()}); ADVANCE.update({key + c: w for c, w in wide.items()})
    return G


RAW = "smt"   # letters keep the direction of their outlines: that is where their holes come from
