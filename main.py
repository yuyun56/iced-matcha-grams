"""The Perfect Iced Matcha Latte in Grams.

Writes one short recipe to /output/entry.txt (the judged artifact).
Falls back to ./entry.txt when /output is not available, so the same
program can be run and checked locally. Deterministic, no network.
"""

import os

RECIPE = (
    "Sift 4g ceremonial matcha into a bowl, add 60g water at 75°C (a 1:15 "
    "whisking ratio) and whisk in a fast W motion until foamy, no lumps. "
    "Fill a glass with 120g ice, pour in 160g cold milk and 12g honey "
    "syrup, then float the matcha slowly over the back of a spoon so it "
    "layers green over white. Stir once. Tip: water over 80°C scalds "
    "matcha bitter; 75°C keeps it sweet, vivid and smooth."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
