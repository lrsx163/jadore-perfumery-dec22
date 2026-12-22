import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 900 characters.
# Verified locally: ENTRY is 824 chars and ingredient weights sum to 10.00 g.
ENTRY = """Golden Pear Bouquet (inspired-by, not J'adore) - one 10 g bottle
Base: musk 0.50 g, vanilla 0.30 g, cedar 0.20 g, blackberry 0.15 g.
Heart: jasmine 0.45 g, lily-of-the-valley 0.35 g, tuberose 0.30 g, freesia 0.25 g, rose 0.25 g, orchid 0.15 g, plum 0.15 g, violet 0.10 g.
Top: pear 0.35 g, melon 0.20 g, magnolia 0.25 g, peach 0.20 g, mandarin 0.25 g, bergamot 0.30 g.
Plus perfumer's alcohol 5.30 g (total 10.00 g); use fragrance oils named for each note.
Mix base into the alcohol in a clean glass vial and swirl, then stir in heart, then top, in that order. Cap, shake 30 seconds, macerate dark and cool 14 days shaking daily, then spray-test and rest 2 more days if sharp.
Patch test: dab a little inside your elbow, wait 24 hours, and stop if red or itchy. Keep from eyes and flame; obey each oil supplier's skin limit."""


def main():
    assert 1 <= len(ENTRY) <= 900, f"entry length {len(ENTRY)} outside 1-900 gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
