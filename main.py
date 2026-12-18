# Draft notes — barista-cold-brew: one cold brew concentrate recipe, <=180 chars.
# Judge checks, in order: all parts present, ratio precision,
# repeatability, flavor balance / bitterness secret, clear steps.
# Ratio: 100g coffee to 800g water = 1:8 by weight, a true concentrate
# strength that still extracts cleanly, not muddy. Round numbers are
# deliberate: easy to weigh, halve or double, nothing to misremember.
# Grind cue "coarse sea-salt" is a visual size a beginner can match
# without a grinder dial number that varies by brand.
# Steep 16h at 21C sits in the sweet zone: under 12h reads sour and
# thin, past 20h pulls woody bitterness even when cold. Naming 21C
# instead of "room temp" removes the last vague variable for repeatability.
# Stirring once for 10s wets every ground for even extraction; no second
# stir, which would knock fines into suspension.
# Pro secret: never squeeze the grounds when filtering. Pressing forces
# bitter fines and oils through the paper; letting it drip keeps the
# cup clean and sweet. Paper-filtering twice catches stray fines.
# Dilution 1:1 with water or ice lands near normal drinking strength,
# and as a ratio it works for any glass size.
# Word budget: numbers and verbs first, zero adjectives spent on mood;
# every clause is an action in order: mix, steep, filter, serve.
import os

ENTRY = (
    "100g coarse sea-salt coffee + 800g cold water in jar; stir 10s, "
    "cover, steep 16h at 21C. Paper-filter twice, never squeeze "
    "grounds (bitter fines!). Dilute 1:1 water/ice."
)


def gate_check(text):
    """Mirror the sealed gate: UTF-8 text, 1-180 chars, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert text.strip(), "entry is only white space"
    text.encode("utf-8")  # must be encodable as UTF-8
    for token in ("100g", "800g", "coarse", "16h", "1:1"):
        assert token in text, f"missing required detail: {token}"


def main():
    gate_check(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
