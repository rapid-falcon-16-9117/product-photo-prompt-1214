"""Emit the product-photo prompt formula as entry.txt."""

import os
from pathlib import Path

FORMULA = (
    "FORMULA (swap [slots] only): [STYLE] studio photo: "
    "[PRODUCT, material, colour, size] on [SURFACE], "
    "[BACKGROUND colour/gradient], "
    "[LIGHT: source, direction, softness, shadow], camera [ANGLE], "
    "[LENS mm], [APERTURE/depth], [COMPOSITION + negative space], "
    "true colour, crisp edges, aspect [RATIO]. "
    "Negative: [hands/text/props/blur/distortion].\n"
    "Example: Minimalist Scandinavian catalogue studio photo: "
    "matte sage ceramic espresso cup, 90ml, on pale oak, "
    "seamless warm-white gradient, softbox upper-left, diffused light, "
    "soft shadow falling right, 45-degree three-quarter view, 85mm lens, "
    "f/8 deep focus, cup low-centre, 40% negative space above, "
    "true colour, crisp edges, aspect 4:5. "
    "Negative: hands, saucer, spoon, steam, text, blur, warped rim, "
    "harsh reflections."
)


REQUIRED_SLOTS = (
    "[STYLE]", "[PRODUCT", "[SURFACE]", "[BACKGROUND", "[LIGHT:",
    "[ANGLE]", "[LENS", "[APERTURE", "[COMPOSITION", "[RATIO]",
    "Negative:", "Example:",
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 780, f"entry is {len(FORMULA)} chars"
    missing = [slot for slot in REQUIRED_SLOTS if slot not in FORMULA]
    assert not missing, f"missing slots: {missing}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
