from PIL import Image
from pathlib import Path


def analyze_image(image_path):
    image = Image.open(image_path).convert("RGB")
    image = image.resize((800, 600))

    resistor_columns = []
    capacitor_columns = []

    for x in range(800):
        white_pixels = 0
        blue_pixels = 0

        for y in range(100, 220):
            r, g, b = image.getpixel((x, y))

            if r > 180 and g > 180 and b > 150:
                white_pixels += 1

        for y in range(280, 430):
            r, g, b = image.getpixel((x, y))

            if b > 150 and b > r + 50 and b > g + 30:
                blue_pixels += 1

        if white_pixels > 30:
            resistor_columns.append(x)

        if blue_pixels > 15:
            capacitor_columns.append(x)

    def count_groups(columns, gap=12):
        if not columns:
            return 0

        count = 1

        for i in range(1, len(columns)):
            if columns[i] - columns[i - 1] > gap:
                count += 1

        return count

    resistors = count_groups(resistor_columns)
    capacitors = count_groups(capacitor_columns)

    missing = max(0, 5 - resistors)

    return {
        "resistors": resistors,
        "capacitors": capacitors,
        "missing_resistors": missing
    }


if __name__ == "__main__":
    folder = Path(__file__).parent / "advanced_dataset"
    image_path = folder / "board_001.png"

    result = analyze_image(image_path)

    print("\n--- VISUAL ANALYSIS REPORT ---")
    print("Image:", image_path.name)
    print("Visible resistors:", result["resistors"])
    print("Visible capacitors:", result["capacitors"])
    print("Missing resistors:", result["missing_resistors"])
    print("Analysis completed!")