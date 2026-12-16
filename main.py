#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Bleu de Chanel style recipe."""
import os

ENTRY = """Blue Kitchen, inspired by Bleu de Chanel (original, 15 g batch)
Weigh on a 0.1 g scale. Top: lemon oil 0.5 g, mint oil 0.3 g. Heart: grapefruit oil 0.6 g, ginger oil 0.4 g. Base: cedarwood oil 0.7 g, sandalwood oil 0.4 g, incense oil 0.1 g. Add perfumer's alcohol 12.0 g. Oils 3.0 g + alcohol 12.0 g = 15.0 g.
Mix in a clean glass bottle: base oils first, then heart, then top; add alcohol, cap and swirl gently until clear.
Macerate: seal and rest 14 days in a cool, dark cupboard, swirling daily for week one, then leave undisturbed; store away from heat.
Patch test: dab a little of the diluted spray on your inner forearm, wait 24 hours, and do not use it if redness or itching appears; keep off broken skin, out of eyes, and off sun-exposed skin.
"""


def main():
    if not 1 <= len(ENTRY) <= 800 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-800 chars, got {len(ENTRY)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
