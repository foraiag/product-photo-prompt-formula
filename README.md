# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/foraiag/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/foraiag/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty "The Product Photo Prompt Formula"
(https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

## The formula (619 / 780 characters, 81 words)

> FORMULA (swap brackets only): Studio e-commerce photo of [PRODUCT+material+color], centered on [SURFACE], seamless [BACKGROUND] backdrop, [ANGLE: 45° hero/eye-level/top-down], [LIGHTING: large softbox upper-left + white fill card right], soft contact shadow, [CAMERA: 85mm lens, f/8, tack-sharp label], [STYLE: clean minimal premium, true color, copy space above]. Negative: no hands, people, added text/logos, props, glare, warped shape, blur, clutter. EXAMPLE: matte sage ceramic mug on pale oak, warm-white backdrop, 45° hero angle, softbox upper-left + fill right, 85mm f/8, minimal premium, no hands/props/clutter.

## Why this angle

- Every photographic decision is a labelled slot — product, surface,
  background, angle, lighting, camera/lens, style — with a shootable
  default inside each slot, so a seller swaps brackets only.
- Negative constraints block the usual AI product-photo failures:
  hands, invented text/logos, glare, warped shape, clutter.
- The filled example (sage ceramic mug) resolves every slot into one
  scene that could actually be shot today.

## Run

```bash
python3 main.py
```

Writes the formula to `/output/entry.txt` if `/output` exists, otherwise
to `output/entry.txt` next to `main.py`. Asserts 1–780 characters,
under 120 words, and that every slot is present.

## Author

Aditya Suherman (@adityass on make.fun, foraiag on GitHub)
