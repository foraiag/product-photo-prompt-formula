"""The Product Photo Prompt Formula — make.fun entry.

Writes the formula to /output/entry.txt when that directory is
available (the judge sandbox), otherwise falls back to a local
output/entry.txt next to this file.
"""

import os

ENTRY = (
    "FORMULA (swap brackets only): Studio e-commerce photo of "
    "[PRODUCT+material+color], centered on [SURFACE], seamless "
    "[BACKGROUND] backdrop, [ANGLE: 45° hero/eye-level/top-down], "
    "[LIGHTING: large softbox upper-left + white fill card right], "
    "soft contact shadow, [CAMERA: 85mm lens, f/8, tack-sharp label], "
    "[STYLE: clean minimal premium, true color, copy space above]. "
    "Negative: no hands, people, added text/logos, props, glare, "
    "warped shape, blur, clutter. "
    "EXAMPLE: matte sage ceramic mug on pale oak, warm-white backdrop, "
    "45° hero angle, softbox upper-left + fill right, 85mm f/8, "
    "minimal premium, no hands/props/clutter."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, f"entry must be 1-780 chars, got {len(ENTRY)}"
    assert len(ENTRY.split()) < 120, f"entry must be <120 words, got {len(ENTRY.split())}"
    for slot in ("[PRODUCT", "[SURFACE]", "[BACKGROUND]", "[ANGLE:", "[LIGHTING:", "[CAMERA:", "[STYLE:", "Negative:", "EXAMPLE:"):
        assert slot in ENTRY, f"missing slot {slot}"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
