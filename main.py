"""Write one cold brew concentrate recipe (<=180 chars) to the output dir.

Formula logic, so the numbers are checkable rather than decorative:
- Steep ratio 1:6 (90 g coffee : 540 g water) is a true concentrate.
- Dilution 1:1.5 (100 g concentrate + 150 g water) lands the served cup at
  1:15 overall (90 g coffee per 1350 g total water), the balanced zone.
- 14 h at 20 C with a coarse, breadcrumb-like grind extracts fully without
  the harsh over-extraction a longer or warmer steep gives.
- Pro secret: sift out the dust-fines before steeping. Fines are the part
  that over-extracts first and turns the cup bitter and muddy; removing
  them keeps the concentrate clean even at concentrate strength.
"""

import os

RECIPE = (
    "90g coffee, breadcrumb-coarse; sift out bitter dust-fines. "
    "Stir 10 sec into 540g cold water (1:6), cover, steep 14h at 20C. "
    "Filter. Serve 100g + 150g cold water (1:1.5) over ice."
)


def main():
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
