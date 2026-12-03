from PIL import Image, ImageDraw
import random
import json
from pathlib import Path

random.seed(42)

folder = Path("defect_dataset")
folder.mkdir(exist_ok=True)

records = []

defect_types = [
    "normal",
    "missing_resistor",
    "broken_track"
] * 10

random.shuffle(defect_types)

for i, defect in enumerate(defect_types, 1):

    image = Image.new("RGB", (800, 600), "#176B3A")
    draw = ImageDraw.Draw(image)

    # Board border
    draw.rectangle((20, 20, 780, 580),
                   outline="gold", width=4)

    # Copper tracks
    for y in [150, 250, 350, 450]:
        draw.line((60, y, 740, y),
                  fill="#C49A45", width=6)

    positions = [100, 250, 400, 550, 700]

    missing = None

    if defect == "missing_resistor":
        missing = random.choice(positions)

    # Resistor positions and labels
    for n, x in enumerate(positions, 1):

        draw.text((x-10, 105), f"R{n}",
                  fill="white")

        # Visible mounting pads
        draw.rectangle((x-35, 140, x-20, 160),
                       fill="silver")
        draw.rectangle((x+20, 140, x+35, 160),
                       fill="silver")

        if x != missing:
            draw.rectangle((x-30, 130, x+30, 170),
                           fill="beige", outline="black")
            draw.line((x, 130, x, 170),
                      fill="brown", width=5)

    # Capacitors
    for x in [150, 350, 550]:
        draw.ellipse((x-25, 300, x+25, 350),
                     fill="blue", outline="white")

    # Integrated circuit
    draw.rectangle((300, 400, 500, 500),
                   fill="black", outline="white")
    draw.text((375, 445), "IC1", fill="white")

    # Simulate broken copper track
    if defect == "broken_track":
        gap = random.randint(200, 600)
        draw.rectangle((gap-15, 244, gap+15, 256),
                       fill="#176B3A")

    filename = f"board_{i:03d}.png"
    image.save(folder / filename)

    records.append({
        "image": filename,
        "questions": [
            {
                "question": "Is a resistor missing from a labelled position?",
                "answer": "yes" if missing is not None else "no"
            },
            {
                "question": "Is the second copper track broken?",
                "answer": "yes" if defect == "broken_track" else "no"
            },
            {
                "question": "How many resistors are present?",
                "answer": 4 if missing is not None else 5
            }
        ],
        "defect_type": defect
    })

    print(f"Generated {filename}")

with open(folder / "ground_truth.json", "w") as file:
    json.dump(records, file, indent=4)

print("\nDefect dataset generated successfully!")
print("Total images: 30")
print("Total questions: 90")