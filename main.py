import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [product + material + color + size], "
    "hero three-quarter view, 85mm lens at f/8, centered on seamless [background] "
    "backdrop, softbox key light 45 degrees left, white fill card right, soft "
    "contact shadow, true-to-life color, tack-sharp label and texture, negative "
    "space above for headline, photorealistic; no props, hands, glare, reflections, "
    "distortion, extra objects.\n"
    "EXAMPLE: E-commerce photo of a matte sage ceramic mug, 350 ml, "
    "three-quarter view, 85mm lens at f/8, centered on seamless warm-ivory "
    "backdrop, softbox key light 45 degrees left, white fill card right, soft "
    "contact shadow, true-to-life color, tack-sharp glaze, negative space above "
    "for headline, photorealistic; no props, hands, glare, reflections, "
    "distortion, extra objects.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
