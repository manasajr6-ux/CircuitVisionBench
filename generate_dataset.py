from PIL import Image, ImageDraw
import random
import os
import json

# Make results reproducible
random.seed(42)

# Create a folder for generated images
os.makedirs("dataset", exist_ok=True)

records = []

# Generate 10 different circuit boards
for i in range(1, 11):

    image = Image.new("RGB", (800, 600), "#176B3A")
    draw = ImageDraw.Draw(image)

    # Board border
    draw.rectangle((20, 20, 780, 580),
                   outline="gold", width=4)

    # Copper tracks
    for y in [150, 250, 350, 450]:
        draw.line((60, y, 740, y),
                  fill="#C49A45", width=6)

    # Random component positions
    resistors = random.sample(
        [100, 250, 400, 550, 700],
        random.randint(2, 5)
    )

    capacitors = random.sample(
        [150, 350, 550, 700],
        random.randint(1, 4)
    )

    # Draw resistors
    for x in resistors:
        draw.rectangle((x-30, 130, x+30, 170),
                       fill="beige", outline="black")
        draw.line((x, 130, x, 170),
                  fill="brown", width=5)

    # Draw capacitors
    for x in capacitors:
        draw.ellipse((x-25, 300, x+25, 350),
                     fill="blue", outline="white")

    # Draw integrated circuit
    draw.rectangle((300, 400, 500, 500),
                   fill="black", outline="white")

    draw.text((375, 445), "IC1", fill="white")

    # Save image
    filename = f"pcb_{i:03d}.png"
    image.save(f"dataset/{filename}")

    # Generate questions and reference answers
    records.append({
        "image": filename,
        "questions": [
            {
                "question": "How many resistors are visible?",
                "answer": len(resistors)
            },
            {
                "question": "How many capacitors are visible?",
                "answer": len(capacitors)
            }
        ]
    })

    print(f"Generated {filename}")

# Save ground-truth answers
with open("dataset/ground_truth.json", "w") as file:
    json.dump(records, file, indent=4)

print("Dataset generated successfully!")
print("Total images: 10")
print("Total questions: 20")