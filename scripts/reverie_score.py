"""Wildfire · Reverie, written out. 64 bars of 12/8 in A minor.

Every line is one voice of one bar, in eighths: `a4` an eighth, `a4:3` a dotted quarter,
`a4:.5` a sixteenth, `g4+e5` a chord, `r` a rest, `s` a gap that is not written. `~` ties a note
to the next one, `^` marks the note it is tied to. `%` rolls a chord.

R, L   the only voice of a hand, or the lower one where there are two
R1, L1 the upper voice
mel    beats (0 3 6 9) whose first note is also a dotted quarter of the melody, with a stem of its own
clef   clef of the right hand from this bar on

engrave-piece.py checks these bars against the notes of the recording, one by one.
"""

BARS = {
 1: dict(R="%c4+e4:3 a4:2 b4 c5 b4:.5 a4:.5 e4:.5 c4:.5 a3 c4 e4", L="a2 e3 a3:2 e3:2 g2:.5 e3:.5 g3 e3 f2 c3 f3"),
 2: dict(R1="a4:3 c5:2 e5 a4+f5:2 e5 d5 b4 g4", R="s:4 g4:2 s:6", L="a3:2 c3 e2 c3 g3 f2 a2 d3 b2 g3 f3"),
 3: dict(R="g4+e5:4 d5 c5 a4:2 c5 a4:.5 f4:.5 e4:.5 d4:.5 c4:.5 b3:.5", L="c3 g3 e3 a2 c3 e3 d2 a2 d3 f2:.5 c3:.5 f3 c3"),
 4: dict(clef="F", mel="0369", R="g#3 d3 e3 a3 c3 e3 b3 c3 e3 c4 c3 e3", L1="e2:3 a2:3 a2:3 e2:3", L="s:6 a1:6"),
 5: dict(mel="0369", R="a3 d3 f3 b3 d3 f3 c4 d3 f3 b3 d3 f3", L1="b2:3 f2:3 b2:2 r f2:3", L="b1:6 s:6"),
 6: dict(mel="0369", R="a3 d3 f3 b3 d3 f3 c4 d3 f3 d4 d3 f3", L="b1+b2:3 b2:2 r b1+b2:2 r b2:2 r"),
 7: dict(mel="0369", R="c4 e3 g#3 b3 e3 g#3 a3 e3 g#3 b3 e3 g#3", L="g#1+g#2:6 b2:3 e2:3"),
 8: dict(R1="c4:3 d4:3 e4:5 d4", R="c4 e3 g#3 d4 e3 g#3 b3:3 r b3 s", L1="s:6 r b2 e3 g#3:3", L="e1+e2:3 b2:3 e1+e2:6"),
 9: dict(clef="G", mel="369", R="e4 a4 b4 c5 e4 a4 e5 e4 a4 d#5 e4 a4", L="r:3 f2 c3 f3 a3 f3 c3 f2 c3 e3"),
 10: dict(mel="0369", R="e5 e4 a4 f5 f4 a4 e5 f4 a4 d5 f4 a4", L="a3 e3 c3 d2 a2 d3 f3 d3 a2 d2 a2 d3"),
 11: dict(mel="0369", R="c5 f4 a4 b4 d4 g#4 c5 d4 g#4 d5 d4 g#4", L="f3 d3 a2 e2 b2 e3 g#3 e3 b2 e2 b2 d3"),
 12: dict(mel="0369", R="f5 d4 g#4 e5 c5 a4 d5 b4 g#4 c5 a4 e4", L="f3 g#3 b3 a1+a2:3 e2+e3:3 a1+a2:3"),
 13: dict(mel="0369", R="b4 g#4 d4 a4 c4 e4 g#4 c4 e4 g4 c4 e4", L="g#1+g#2:3 a1+a2:3 a2:2 r a1+a2:2 r"),
 14: dict(mel="0369", R="f#4 c4 e4 f4 c4 e4 d4 f4 a4 e4 c4 a3", L="a2:2 r a1+a2:3 d2+d3:3 a2:3"),
 15: dict(mel="0369", R="c4 e4 a4 g4 a3 c4 f#4 a3 c4 f4 a3 c4", L="e3:3 a1+a2:3 a2:2 r a1+a2:2 r"),
 16: dict(mel="0369", R="e4 a3 c4 d4 a3 c4 d4 f3 a3 b3 g#3 e3", L="a2:2 r d2+d3:3 d2:3 e2:3"),
 17: dict(R="a3:2 c4 e4:2 a4:3 b4 c5:2 e5", L="f1+f2:2 c3 f3:2 c3 a2:2 c3 f3 c3 e3"),
 18: dict(R1="a4+c5:4 b4 c5 a4:2 g4 a4:2 c5", R="s:6 e4:2 c4 s:3", L="f2 c3 f3 c4 a3 f3 f2 c3 e3 a3 g3 c3"),
 19: dict(R1="g4+e5:3 c5:2 d5 c5:2 g4 b4:2 c5", R="s:6 e4:2 d4 s:3", L="e2 c3 e3 g3 c4 e3 e2 g2 c3 e3 c3 g2"),
 20: dict(R1="a4+f5:3 e5:2 d5 c5:2 a4 a4+e5:2 d5", R="s:3 f4:3 f4:3 s:3", L="d2 a2 d3 f3 d3 a2 d2 a2 c3 f3 a3 f3"),
 21: dict(R1="g4+b4:4 d5 f5 e5:2 d5 b4:2 g4", R="s:6 g4:2 f4:2 e4 d4", L="g2 d3 g3 b3 d4 g3 g2 d3 f3 b3 f3 d3"),
 22: dict(R1="g4+e5:4 d5 c5 bb4:2 c#5 a4+e5:2 g5", R="s:6 e4:3 s:3", L="c2 g2 e3 g3 e3 g2 c#2 a2 e3 g3 a3 e3"),
 23: dict(R1="d5+a5:4 g5 f5 e5:2 d5 c5 e5 d5", R="s:6 a4:3 a4:3", L="d2 a2 d3 f3 a3 f3 f2 a2 d3 f3 d3 a2"),
 24: dict(R="d4+b4:2 d5 f5:2 a5 d5+g#5:2 f5 b4+e5:2 d5", L="b1 f2 b2 d3 f3 d3 e2 b2 d3 g#3 e3 b2"),
 25: dict(R="e4+a4+c5:4 b4 a4 e4:2 a4 b4:2 c5", L="a1 e2 c3 e3 a3 c4 a2 e3 a3 b3 c4 a3"),
 26: dict(mel="0369", R="a4 e4 c4 g#4 c4 e4 g4 c4 e4 f#4 c4 e4", L="a2 e3 a3 e3 a3 e3 g2 e3 g3 a3 g3 e3"),
 27: dict(mel="0369", R="f4 a3 c4 a4 c4 e4 d4 f3 a3 f4 a3 d4", L="f2 c3 f3 a3 f3 c3 b1 f2 b2 d3 f3 b2"),
 28: dict(R1="e4:3 d4:3 b3+d4:2 c4 g#3+b3+e4:3", R="e4 a3 c4 d4 g#3 b3 s:6", L="e2+e3:3 b2 e3 b2 e2+e3:3 b2:2 e3"),
 29: dict(R="r:2 e3 a3 b3 r c4:2 a3 c4+e4:2 c4", L="a1+a2:2 r a2 r e2 a1+a2:2 e2 a2:2 g2"),
 30: dict(R="a3+c4:2 e4 a4 b4 r c5:2 a4 c5+e5:2 c5", L="f1+f2:2 c3 f3 r c3 f2+f3:2 c3 f2:2 e2"),
 31: dict(R="f4+a4:2 a4 d5 e5 r d5+f5:2 d5 f5+a5:2 f5", L="d2+d3:2 a2 d3 a2 r b1+b2:2 f2 b2:2 a2"),
 32: dict(R="g#4+b4+e5:2 b4 g#4 b4 d5 f5 d5 b4 e4 a4 b4", L="g#1+g#2:2 b2 e3:2 e2 e1+e2:2 b2 d3 b2 e2"),
 33: dict(mel="0369", R="c5 e4 a4 e5 e4 a4 d#5 e4 a4 e5 e4 a4", L="a1 e2 c3 e3 a3 e3 g2 c3 e3 a3 e3 c3"),
 34: dict(mel="0369", R="a5 c5 e5 g#5 b4 e5 g5 c5 e5 f#5 c5 e5", L="f2 c3 f3 a3 c4 f3 e2 a2 c3 e3 c3 a2"),
 35: dict(mel="0369", R="f5 a4 d5 e5 a4 d5 d5 g#4 b4 b4 d4 g#4", L="b1 f2 b2 d3 f3 a3 g#2 b2 d3 e3 d3 b2"),
 36: dict(mel="0369", R="a4 c4 e4 b4 e4 a4 c#5 e4 a4 e5 g4 c#5", L="a1+a2:2 e2 c3 e3 c3 c#2+c#3:2 a2 e3 g3 e3"),
 37: dict(mel="0369", R="f5 a4 d5 a5 a4 d5 g#5 a4 d5 a5 a4 d5", L="d2 a2 d3 f3 a3 f3 c3 f3 a3 f3 d3 a2"),
 38: dict(mel="0369", R="bb5 d5 f5 a5 d5 f5 g5 bb4 d5 f5 bb4 d5", L="bb1 f2 d3 f3 bb3 f3 g2 d3 g3 bb3 g3 d3"),
 39: dict(mel="036", R="e5 b4 g#4 d5 b4 f4 c5 a4 e4 a4 c5 e5", L="g#1+g#2:2 e2 b2 d3 b2 a1+a2:2 e2 c3 a2 e2"),
 40: dict(mel="0", R="f5 d5 b4 g#4 b4 d5 f5 g#5 b5 d6:2 b5", L="e1+e2:2 b2 e3 f3 g#3 b3:2 d4 e4:3"),
 41: dict(mel="0369", R="a5+c6:2 e5 g5+b5 e5 c5 e5+a5 c5 a4 c5+e5 a4 e4", L="a1+a2:2 e2 a2 c3 a2 g1+g2:2 e2 g2 c3 g2"),
 42: dict(mel="0369", R="a4+c5 f4 a4 c5+f5 a4 c5 e5+g5 c5 e5 g5+c6 e5 g5", L="f1+f2:2 c3 f3 a3 c3 e2+e3:2 g2 c3 e3 c3"),
 43: dict(mel="0369", R="f5+a5 d5 a4 e5+g5 c5 a4 d5+f5 b4 f4 b4+d5 a4 f4", L="d2+d3:2 a2 d3 f3 a2 b1+b2:2 f2 b2 d3 f2"),
 44: dict(R="g#4+b4+e5:2 b4 g#4 b4 d5 d5+f5:2 d5 b4+e5:3", L="e1+e2:3 b1+b2:3 e2+e3:3 g#2+g#3:3"),
 45: dict(mel="0369", R="e5 c5 a4 d5 b4 g#4 c5 a4 e4 b4 g#4 d4", L="a1+a2:3 e2+e3:3 a1+a2:3 g#1+g#2:3"),
 46: dict(mel="0369", R="a4 c4 e4 b4 e4 a4 g4:2 e4 c5 g4 e4", L="a1+a2:2 e3 a3 e3:2 g2 c3 e3 g3 e3 c3"),
 47: dict(R1="a4:3 f4:3 r d4:2 g#3+e4:3", R="a4:2 e4 f4 d4 a3 b3:3 s:3", L="f2 c3 f3 a3 f3 c3 e2 b2 e3:2 b2:2"),
 48: dict(R="e3:3 a3:2 b3 c4 e4:.5 f4 e4:.5 a4:3", L="a1 e2 a2:2 c3:2 f2:.5 c3:.5 f3 c3 f2 a2 c3"),
 49: dict(R1="c5:2 e5 a4+f5:2 e5 d5 b4 g4 g4+e5:3~", R="s g4:2 s:9", L="e2 c3 e3 d2 a2 f3 g2 b2 f3 e2 g2 c3"),
 50: dict(R="^g4+^e5 d5 c5 a4 e4 c4 e4 f4 e4 d4 c4:.5 b3:.5 f3:.5 a3:.5", L="a2 c3 e3 d2 a2 d3 f2 a2 c3 d2:.5 a2:.5 d3 a2"),
 64: dict(R1="s:4 e4:2 a4 b4:2 a4:3", R="a3:3~ ^a3+c4:3~ ^a3+^c4:6", L1="s:2 e3:4 s:6", L="a1+a2:9 a2+e3:3"),
}
BARS[51] = dict(BARS[4])
for _b in range(52, 64):  # the return is the same music
    BARS[_b] = dict(BARS[_b - 47])

# above the staff: bar, beat, words, dotted quarters a minute as played
WORDS = [(1, 0, "Rubato", 100), (4, 0, "più mosso", 156), (16, 6, "rit.", 0), (17, 0, "Cantabile", 144), (28, 6, "rit.", 0),
         (29, 0, "Agitato", 178), (41, 0, "Appassionato", 160), (45, 0, "Descent", 148), (47, 0, "rit.", 0),
         (48, 0, "Tempo primo", 100), (51, 0, "più mosso", 156), (63, 6, "rit.", 0), (64, 0, "Coda", 84)]
# between the staves
_REPRISE = lambda d: [(4 + d, 0, "p"), (8 + d, 6, "mf"), (11 + d, 0, "f"), (16 + d, 9, "p")]
DYNAMICS = [(1, 0, "p")] + _REPRISE(0) + [(17, 3, "p"), (23, 0, "mf"), (26, 0, "mp"), (29, 0, "p"), (32, 0, "f"),
            (41, 0, "ff"), (47, 0, "p"), (48, 0, "p")] + _REPRISE(47) + [(64, 0, "pp")]
DYNAMICS = [d for d in DYNAMICS if d[:2] not in ((16, 9), (63, 9))]
_HAIR = lambda d: [(6 + d, 0, 7 + d, 9, 1), (13 + d, 0, 15 + d, 9, -1)]
HAIRPINS = _HAIR(0) + [(21, 0, 22, 9, 1), (27, 6, 28, 9, -1), (30, 0, 31, 9, 1), (39, 6, 40, 9, 1), (45, 0, 46, 9, -1)] + _HAIR(47)
# phrases of the right hand: from bar, eighth to bar, eighth
_SLUR = lambda d: [(4 + d, 0, 5 + d, 9), (6 + d, 0, 7 + d, 9), (9 + d, 0, 10 + d, 9), (11 + d, 0, 12 + d, 9), (13 + d, 0, 14 + d, 9), (15 + d, 0, 16 + d, 9)]
SLURS = [(1, 3, 1, 11), (2, 3, 2, 11), (3, 0, 3, 11.5)] + _SLUR(0) + [
         (17, 0, 17, 11), (18, 0, 18, 11), (19, 0, 19, 11), (20, 0, 20, 11), (21, 0, 21, 11), (22, 0, 22, 11), (23, 0, 23, 11), (24, 0, 24, 11), (25, 0, 25, 11),
         (26, 0, 27, 9), (33, 0, 34, 9), (35, 0, 36, 9), (37, 0, 38, 9), (45, 0, 46, 9), (48, 3, 48, 9), (49, 3, 49, 8), (50, 1, 50, 11.5)] + _SLUR(47)
