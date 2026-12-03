from PIL import Image
from pathlib import Path
import json

source = Path("defect_dataset")
output = Path("advanced_dataset")
output.mkdir(exist_ok=True)

with open(source / "ground_truth.json") as file:
    records = json.load(file)

advanced_records = []

for record in records:

    image = Image.open(
        source / record["image"]
    ).convert("RGB")

    present = []
    missing = []

    positions = [100, 250, 400, 550, 700]

    for n, x in enumerate(positions, 1):

        label = f"R{n}"

        if image.getpixel((x-15, 150)) == (245, 245, 220):
            present.append(label)
        else:
            missing.append(label)

    continuous = all(
        image.getpixel((x, 250)) == (196, 154, 69)
        for x in range(60, 741)
    )

    if missing:
        defect = "missing_resistor"
    elif not continuous:
        defect = "broken_track"
    else:
        defect = "normal"

    questions = [
        {
            "category": "localization",
            "question": "Which labelled resistor is missing? Answer none if all are present.",
            "answer": missing[0] if missing else "none"
        },
        {
            "category": "counting",
            "question": "How many resistors are present?",
            "answer": len(present)
        },
        {
            "category": "spatial_reasoning",
            "question": "Which visible resistor is leftmost?",
            "answer": present[0]
        },
        {
            "category": "connectivity",
            "question": "Is the second copper track from the top continuous?",
            "answer": "yes" if continuous else "no"
        },
        {
            "category": "classification",
            "question": "Classify the board as normal, missing_resistor, or broken_track.",
            "answer": defect
        }
    ]

    image.save(output / record["image"])

    advanced_records.append({
        "image": record["image"],
        "questions": questions
    })

    print("Processed:", record["image"])

with open(output / "ground_truth.json", "w") as file:
    json.dump(advanced_records, file, indent=4)

print("\nAdvanced dataset generated successfully!")
print("Total images:", len(advanced_records))
print("Total questions:", len(advanced_records) * 5)
print("Visual reasoning categories: 5")