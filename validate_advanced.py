import json
from pathlib import Path
from collections import Counter
from PIL import Image

folder = Path(__file__).parent / "advanced_dataset"

with open(folder / "ground_truth.json", "r", encoding="utf-8") as f:
    records = json.load(f)

total = 0
passed = 0
categories = Counter()

for record in records:
    image_path = folder / record["image"]

    try:
        with Image.open(image_path) as img:
            img.verify()
        image_valid = True
    except Exception:
        image_valid = False

    for task in record["questions"]:
        total += 1

        category = task.get("category", "")
        question = task.get("question", "")
        answer = task.get("answer")

        categories[category] += 1

        valid = (
            image_valid
            and bool(category)
            and bool(question)
            and answer is not None
            and answer != ""
        )

        if valid:
            passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(record["image"], category, status)

print("\n--- ADVANCED VALIDATION REPORT ---")
print("Total images:", len(records))
print("Total questions:", total)
print("Passed:", passed)
print("Failed:", total - passed)

accuracy = passed / total * 100 if total else 0
print("Dataset validation rate:", accuracy, "%")

print("\n--- CATEGORY BREAKDOWN ---")

for category, count in categories.items():
    print(category, ":", count)