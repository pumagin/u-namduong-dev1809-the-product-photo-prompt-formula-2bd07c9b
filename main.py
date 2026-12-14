import os

ENTRY = """FORMULA: Studio e-commerce hero photo of [PRODUCT: material, colour, key detail], centred at 70% of a 4:5 frame, on [SURFACE + one prop], [seamless BACKGROUND], lit by [LIGHTING: softbox direction + rim/fill], [ANGLE], [LENS at f/8], [STYLE], tack-sharp texture/label, true colour, soft contact shadow; single product, no hands, clutter, extra logos or warped text.
EXAMPLE: Matte sage ceramic pour-over dripper, ribbed walls, centred at 70% of a 4:5 frame, on pale oak with coffee beans, seamless warm-cream backdrop, large softbox upper-left + faint right rim, 45° three-quarter, 85mm at f/8, minimal premium catalogue, tack-sharp glaze, true colour, soft contact shadow; single product, no hands, clutter, extra logos or warped text."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
