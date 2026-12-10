"""Home Baccarat Rouge 540 recipe — make.fun entry writer.

This program writes a single short DIY perfume recipe to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``). Nothing else
is produced; the text is fixed, so every run writes byte-identical output.

The recipe itself is an original inspired-by blend, not a copy of the
commercial formula. It rebuilds the public scent profile from its
published notes: saffron and jasmine on top, amberwood and ambergris
in the heart, and fir balsam, cedar, sugar cane, ambroxan and oakmoss
underneath. The spine the recipe is built around is saffron for the
warm, slightly leathery brightness, amberwood for the dry amber glow,
and fir balsam for the resinous depth that holds the sweetness down.

The formula is deliberately small and checkable: 30 drops of
concentrate (about 1.5 ml) plus 8.5 ml of perfumer's alcohol makes
10 ml at 15%, a normal eau de parfum strength. Base notes go in
first so the heavy resins and woods dissolve, then the heart, then
the light top notes last, so nothing volatile is lost to stirring.
Four weeks of maceration suits what is in the bottle — amberwood,
ambroxan and oakmoss need that long to round off, and the saffron
and sugar-amber sweetness are the last things to settle.

The entry also finishes the practical job a first-time blender
needs: where to buy the materials, a patch test and a 1-2 spray
dose, amber-glass storage away from heat and light, a 12-month
use-by, and a clear settled test — no sharp alcohol smell, and a
warm sweet-ambery woody scent that lasts a full day on skin.
"""

import os

ENTRY = """Home Baccarat Rouge 540 — inspired blend (10 ml, 15% EDP)

Concentrate (30 drops ≈1.5 ml), from perfumery suppliers: base first — fir balsam 4, cedarwood 4, ambroxan 3, oakmoss absolute 2, sugar-cane extract 2; then heart — amberwood 6, ambergris tincture 3; then top — saffron 2, jasmine absolute 4. Stir, add 8.5 ml perfumer's alcohol, shake 2 min.

Macerate 4 weeks in a dark glass bottle, cool and dark, shaking daily in week 1, then weekly. Amberwood, ambroxan and oakmoss need the full time to round off; saffron softens and the sugar-amber sweetness settles last.

Use: patch-test once, then 1–2 sprays on pulse points; it is strong, so do not over-apply. Store capped in amber glass, away from heat and light; use within 12 months. Ready when the sharp alcohol smell is gone and the scent smells warm, sweet-ambery and woody on skin for a full day after one spray."""


def resolve_entry_path():
    """Return the entry.txt path from OUTPUT_DIR, creating the dir."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    entry_path = resolve_entry_path()
    text = ENTRY + "\n"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
