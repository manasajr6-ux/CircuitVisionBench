import json
import csv
from pathlib import Path
from collections import defaultdict
from advanced_engine import answer_question

BASE = Path(__file__).resolve().parent
DATASET = BASE / "unseen_dataset"

with open(DATASET / "ground_truth.json",
          "r", encoding="utf-8") as f:
    records = json.load(f)

total = 0
correct = 0
unsupported = 0
categories = defaultdict(lambda: [0, 0])
results = []


def normalize(value):
    return str(value).strip().lower().replace(" ", "_")


for record in records:

    image_path = DATASET / record["image"]

    for task in record["questions"]:

        question = task["question"]
        expected = task["answer"]
        category = task["category"]

        try:
            predicted = answer_question(
                image_path, question
            )
        except Exception as error:
            predicted = "Error: " + str(error)

        passed = (
            normalize(predicted) ==
            normalize(expected)
        )

        if "not supported" in str(predicted).lower():
            unsupported += 1

        total += 1
        categories[category][1] += 1

        if passed:
            correct += 1
            categories[category][0] += 1

        status = "PASS" if passed else "FAIL"

        results.append([
            record["image"],
            category,
            question,
            expected,
            predicted,
            status
        ])

        print(record["image"], category, status)


accuracy = correct / total * 100 if total else 0

print("\n--- BENCHMARK EVALUATION REPORT ---")
print("Total images:", len(records))
print("Total questions:", total)
print("Correct answers:", correct)
print("Incorrect answers:", total - correct)
print("Unsupported questions:", unsupported)
print(f"Overall accuracy: {accuracy:.2f}%")

print("\n--- CATEGORY-WISE ACCURACY ---")

for category, scores in categories.items():

    passed, count = scores
    rate = passed / count * 100 if count else 0

    print(f"{category}: {rate:.2f}%")
with open(BASE / "unseen_results.csv",
          "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Image",
        "Category",
        "Question",
        "Expected Answer",
        "Predicted Answer",
        "Status"
    ])

    writer.writerows(results)

print("\nResults saved to unseen_results.csv")
with open(BASE / "benchmark_results.csv",
          "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Image",
        "Category",
        "Question",
        "Expected Answer",
        "Predicted Answer",
        "Status"
    ])

    writer.writerows(results)

print("\nResults saved to unseen_results.csv")