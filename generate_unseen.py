from PIL import Image, ImageDraw
from pathlib import Path
import random
import json

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "unseen_dataset"
OUTPUT.mkdir(exist_ok=True)

random.seed(2026)

records = []

defect_types = (
    ["normal"] * 34
    + ["missing_resistor"] * 33
    + ["broken_track"] * 33
)

random.shuffle(defect_types)

for i, defect in enumerate(defect_types, 1):

    background = (
        random.randint(15, 40),
        random.randint(85, 120),
        random.randint(40, 70)
    )

    image = Image.new("RGB", (800, 600), background)
    draw = ImageDraw.Draw(image)

    draw.rectangle(
        (20, 20, 780, 580),
        outline="gold",
        width=4
    )

    for y in [150, 250, 350, 450]:
        draw.line(
            (60, y, 740, y),
            fill="#C49A45",
            width=random.randint(5, 8)
        )

    positions = [
        x + random.randint(-8, 8)
        for x in [100, 250, 400, 550, 700]
    ]

    missing_index = None

    if defect == "missing_resistor":
        missing_index = random.randrange(5)

    present = []
    missing = []

    for n, x in enumerate(positions):

        label = f"R{n + 1}"

        draw.text((x - 10, 105), label, fill="white")

        draw.rectangle(
            (x - 35, 140, x - 20, 160),
            fill="silver"
        )

        draw.rectangle(
            (x + 20, 140, x + 35, 160),
            fill="silver"
        )

        if n == missing_index:
            missing.append(label)
        else:
            present.append(label)

            half_width = random.randint(27, 33)
            half_height = random.randint(18, 23)

            draw.rectangle(
                (
                    x - half_width,
                    150 - half_height,
                    x + half_width,
                    150 + half_height
                ),
                fill="beige",
                outline="black"
            )

            draw.line(
                (x, 150 - half_height,
                 x, 150 + half_height),
                fill="brown",
                width=5
            )

    for x in [150, 350, 550]:

        radius = random.randint(22, 28)

        draw.ellipse(
            (x - radius, 300,
             x + radius, 350),
            fill="blue",
            outline="white"
        )

    draw.rectangle(
        (300, 400, 500, 500),
        fill="black",
        outline="white"
    )

    draw.text((375, 445), "IC1", fill="white")

    if defect == "broken_track":

        gap = random.randint(200, 600)
        half_gap = random.randint(12, 22)

        draw.rectangle(
            (gap - half_gap, 238,
             gap + half_gap, 262),
            fill=background
        )

    filename = f"unseen_{i:03d}.png"

    image.save(OUTPUT / filename)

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
            "answer": "no" if defect == "broken_track" else "yes"
        },
        {
            "category": "classification",
            "question": "Classify the board as normal, missing_resistor, or broken_track.",
            "answer": defect
        }
    ]

    records.append({
        "image": filename,
        "questions": questions
    })

    print("Generated:", filename)

with open(
    OUTPUT / "ground_truth.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(records, file, indent=4)

print("\nUnseen dataset generated successfully!")
print("Total images:", len(records))
print("Total questions:", len(records) * 5)
print("Visual reasoning categories: 5")