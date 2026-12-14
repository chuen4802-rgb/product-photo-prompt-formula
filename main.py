#!/usr/bin/env python3
"""Product Photo Prompt Formula - writes entry.txt to /output."""
import os

ENTRY = (
    "FORMULA (swap only product/hero/background to reuse): "
    "[product + material/color], [hero detail], on [surface + seamless background], "
    "[lighting + direction + bounce], [camera angle], [lens + aperture], "
    "[style], [composition + negative space], [shadow/reflection], "
    "no hands, text, props, or logo distortion, photorealistic, sharp focus.\n"
    "EXAMPLE: matte sage ceramic mug, speckled glaze and C-handle facing right, "
    "on pale oak table with seamless warm-white backdrop, soft window light "
    "from left with white bounce card, 45-degree eye-level hero shot, "
    "85mm lens at f/8, clean minimal studio style, centered with breathing "
    "room above, soft natural shadow to right, no hands, text, props, or "
    "logo distortion, photorealistic, sharp focus."
)


def main():
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
