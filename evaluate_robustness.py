from PIL import Image, ImageEnhance, ImageFilter
from pathlib import Path
from collections import defaultdict
from advanced_engine import answer_question
import random
import json
import csv

BASE = Path(__file__).resolve().parent
DATASET = BASE / "unseen_dataset"
OUTPUT = BASE / "robustness_dataset"

OUTPUT.mkdir(exist_ok=True)

random.seed(2027)

with open(DATASET / "ground_truth.json",
          encoding="utf-8") as f:
    records = json.load(f)


def add_noise(image):

    noisy = image.copy()
    pixels = noisy.load()

    for y in range(noisy.height):
        for x in range(noisy.width):

            r, g, b = pixels[x, y]
            noise = random.randint(-20, 20)

            pixels[x, y] = (
                max(0, min(255, r + noise)),
                max(0, min(255, g + noise)),
                max(0, min(255, b + noise))
            )

    return noisy


def normalize(value):
    return str(value).strip().lower().replace(" ", "_")


tests = {
    "noise": lambda img: add_noise(img),

    "low_brightness": lambda img:
        ImageEnhance.Brightness(img).enhance(0.75),

    "high_brightness": lambda img:
        ImageEnhance.Brightness(img).enhance(1.25),

    "blur": lambda img:
        img.filter(ImageFilter.GaussianBlur(2)),

    "rotation": lambda img:
        img.rotate(3, fillcolor=(25, 100, 55))
}

scores = defaultdict(lambda: [0, 0])
results = []

for test_name, transform in tests.items():

    print("\nTesting:", test_name)

    test_folder = OUTPUT / test_name
    test_folder.mkdir(exist_ok=True)

    for record in records:

        image = Image.open(
            DATASET / record["image"]
        ).convert("RGB")

        modified = transform(image)

        image_path = test_folder / record["image"]
        modified.save(image_path)

        for task in record["questions"]:

            expected = task["answer"]

            try:
                predicted = answer_question(
                    image_path,
                    task["question"]
                )
            except Exception as error:
                predicted = "Error: " + str(error)

            passed = (
                normalize(predicted)
                == normalize(expected)
            )

            scores[test_name][1] += 1

            if passed:
                scores[test_name][0] += 1

            results.append([
                test_name,
                record["image"],
                task["category"],
                task["question"],
                expected,
                predicted,
                "PASS" if passed else "FAIL"
            ])

        print(test_name, record["image"], "completed")


print("\n--- ROBUSTNESS EVALUATION REPORT ---")

total_correct = 0
total_questions = 0

for test_name, score in scores.items():

    correct, total = score

    accuracy = correct / total * 100

    total_correct += correct
    total_questions += total

    print(
        f"{test_name}: {accuracy:.2f}% "
        f"({correct}/{total})"
    )

print("\nTotal questions:", total_questions)
print("Correct answers:", total_correct)
print("Incorrect answers:", total_questions - total_correct)

print(
    f"Overall robustness accuracy: "
    f"{total_correct / total_questions * 100:.2f}%"
)

with open(BASE / "robustness_results.csv",
          "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Test",
        "Image",
        "Category",
        "Question",
        "Expected Answer",
        "Predicted Answer",
        "Status"
    ])

    writer.writerows(results)

print("\nResults saved to robustness_results.csv")