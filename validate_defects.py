from PIL import Image
import json
from pathlib import Path

folder = Path("defect_dataset")

with open(folder / "ground_truth.json") as file:
    records = json.load(file)

passed = 0
total = 0

for record in records:

    image = Image.open(
        folder / record["image"]
    ).convert("RGB")

    # Count visible resistors
    resistors = 0

    for x in [100, 250, 400, 550, 700]:
        if image.getpixel((x-15, 150)) == (245, 245, 220):
            resistors += 1

    # Detect missing resistor
    missing = "yes" if resistors < 5 else "no"

    # Detect broken copper track
    broken = "no"

    for x in range(60, 741):
        if image.getpixel((x, 250)) != (196, 154, 69):
            broken = "yes"
            break

    detected = {
        "Is a resistor missing from a labelled position?": missing,
        "Is the second copper track broken?": broken,
        "How many resistors are present?": resistors
    }

    for task in record["questions"]:

        expected = task["answer"]
        actual = detected[task["question"]]

        total += 1

        if expected == actual:
            passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(record["image"], task["question"], status)

print("\n--- DEFECT VALIDATION REPORT ---")
print("Total images:", len(records))
print("Total questions:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print("Validation accuracy:", passed / total * 100, "%")