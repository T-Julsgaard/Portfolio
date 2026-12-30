"""Turn a project file from the piano player (Play.html > Download project) into the
notes the site plays: audio/wildfire-reverie.json.

    python scripts/import-piece.py "path/to/project.json" "path/to/Play.html"

Play.html supplies the bars, beats and sections of "New start 2", which a copy of it shares.
The recording (audio/wildfire-reverie.m4a) has to be made from the same notes; see
docs/final-fight.md.
"""
import io, json, re, sys
from pathlib import Path

EDITION = "New start 2"
OUT = Path(__file__).resolve().parent.parent / "audio" / "wildfire-reverie.json"


def timeline(play):
    """Beats and section starts of the edition, in seconds of the recording."""
    with io.open(play, encoding="utf-8") as f:
        for line in f:
            if line.startswith('{"piece"') and EDITION in line[:400]:
                break
        else:
            sys.exit(f"{EDITION} is not in {play}")

    def value(key):
        at = re.search(r'"?%s"?:' % key, line).end()
        return json.JSONDecoder().raw_decode(line[at:])[0]

    bars = value("bars")
    return value("beats"), [[s[1], round(s[2] if len(s) > 2 else bars[s[0]], 3) if s[0] else 0] for s in value("sections")]


def main(project, play):
    with io.open(project, encoding="utf-8") as f:
        notes = json.load(f)["notes"]
    beats, sections = timeline(play)
    # start and length in ms, key (MIDI number), loudness 1-127, hand 0 left 1 right
    rows = sorted([round(t * 1000), k, max(30, round(d * 1000)), v, h] for t, k, d, v, h, _ in notes)
    data = {"name": "Wildfire · Reverie", "by": "Thomas Julsgaard", "sections": sections,
            "beats": [round(b, 3) for b in beats], "notes": rows}
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(rows)} notes, {len(beats)} beats, {OUT.stat().st_size} bytes -> {OUT}")
    print(sections)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
