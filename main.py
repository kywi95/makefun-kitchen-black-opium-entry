"""Kitchen Perfumery: An Inspired-By Black Opium Recipe."""

import os

ENTRY = """Black Opium-inspired kitchen perfume, 30 g batch (about 15% strength)
Weigh on a 0.1 g kitchen scale into a clean glass bottle, base first: patchouli oil 0.4 g, cedarwood oil 0.2 g, vanilla absolute 1.0 g, coffee absolute 1.2 g, jasmine absolute 0.6 g, orange blossom absolute 0.5 g, pear accord 0.4 g, pink pepper oil 0.2 g. That is 4.5 g of scent matching the public notes: black coffee and vanilla up front, jasmine and orange blossom in the heart, pear and pink pepper on top, patchouli and cedar underneath.
Add 25.5 g perfumer's alcohol (or 190-proof grain alcohol), cap, and swirl until blended. Macerate 2 weeks in a cool dark cupboard, shaking daily the first week, then cure 1 more week undisturbed. If cloudy, pass through a coffee filter into a 30 ml spray bottle.
Safety: patch-test a drop on the inner elbow and wait 24 hours before wearing; stop if it itches or reddens. Keep off eyes and broken skin, away from flame and children, and follow each supplier's skin-use limits."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 characters, got {len(text)}"
    for note in ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
                 "pink pepper", "patchouli", "cedar"):
        assert note in text.lower(), f"missing public note: {note}"
    assert "patch-test" in text.lower(), "patch-test safety note required"
    assert "macerate" in text.lower(), "maceration time required"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
