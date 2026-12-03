from PIL import Image
import json
from pathlib import Path

dataset = Path("dataset")

with open(dataset / "ground_truth.json") as file:
    records = json.load(file)

passed = 0
total = 0

for record in records:

    image = Image.open(
        dataset / record["image"]
    ).convert("RGB")

    # Count resistors using image pixels
    resistors = 0

    for x in [100, 250, 400, 550, 700]:
        if image.getpixel((x-15, 150)) == (245, 245, 220):
            resistors += 1

    # Count capacitors using image pixels
    capacitors = 0

    for x in [150, 350, 550, 700]:
        if image.getpixel((x, 325)) == (0, 0, 255):
            capacitors += 1

    detected = {
        "How many resistors are visible?": resistors,
        "How many capacitors are visible?": capacitors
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

        print(
            record["image"],
            task["question"],
            status
        )

print("\n--- VALIDATION REPORT ---")
print("Total questions:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print("Validation accuracy:", passed / total * 100, "%")