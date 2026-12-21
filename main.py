import os

ENTRY = """Good Girl, inspired - kitchen batch, 30 g (20% scent)

Weigh (0.1 g kitchen scale) into a clean glass bottle:
tuberose 1.4 g, jasmine sambac 1.1 g - bright floral heart
coffee 0.7 g, cacao 0.6 g - warm middle
almond 0.8 g, tonka bean 0.7 g, vanilla 0.7 g - sweet base
perfumer's alcohol 24.0 g - unscented carrier only, not a note
Total: 30.0 g. The florals lead, coffee-cacao warms, the base sweetens.

Mix in order: base first, then coffee and cacao, then florals. Add half the alcohol, cap, shake 1 minute until clear, add the rest, shake again. Label with the date.
Macerate capped in a cool, dark cupboard for 14 days: shake gently daily in week one, then every other day. It softens and blends; use after day 14.

Patch test first: dab a drop inside your elbow, wait 24 hours, use only with no redness or itch. If it stings, wash off and stop.
Safety: alcohol is flammable, keep from flames and heat. Avoid eyes, broken skin and mouth; keep from children. Spray lightly on skin.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
