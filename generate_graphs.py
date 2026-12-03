import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import csv
from pathlib import Path
from collections import defaultdict

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "research_graphs"
OUTPUT.mkdir(exist_ok=True)


def read_results(filename):

    with open(BASE / filename,
              encoding="utf-8") as f:
        return list(csv.DictReader(f))


def accuracy(rows):

    correct = sum(
        row["Status"] == "PASS"
        for row in rows
    )

    return correct / len(rows) * 100


def bar_graph(labels, values, title, filename):

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        labels, values,
        color="#2878B5",
        width=0.6
    )

    plt.ylim(0, 115)
    plt.ylabel("Accuracy (%)")
    plt.title(title, fontweight="bold")
    plt.grid(axis="y", alpha=0.2)

    for bar, value in zip(bars, values):

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            value + 2,
            f"{value:.2f}%",
            ha="center"
        )

    plt.xticks(rotation=15)
    plt.tight_layout()

    plt.savefig(
        OUTPUT / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Saved:", filename)


development = read_results(
    "benchmark_results_100.csv"
)

unseen = read_results(
    "unseen_results_100.csv"
)

robustness = read_results(
    "robustness_results_baseline.csv"
)


# Graph 1: Benchmark comparison

bar_graph(
    ["Development", "Unseen", "Robustness"],
    [
        accuracy(development),
        accuracy(unseen),
        accuracy(robustness)
    ],
    "CircuitVisionBench - Benchmark Accuracy",
    "01_benchmark_comparison.png"
)


# Graph 2: Robustness comparison

tests = defaultdict(list)

for row in robustness:
    tests[row["Test"]].append(row)

bar_graph(
    [name.replace("_", " ").title()
     for name in tests],
    [accuracy(rows) for rows in tests.values()],
    "Performance Under Image Distortions",
    "02_robustness_comparison.png"
)


# Graph 3: Category-wise accuracy

categories = defaultdict(list)

for row in robustness:
    categories[row["Category"]].append(row)

bar_graph(
    [name.replace("_", " ").title()
     for name in categories],
    [accuracy(rows)
     for rows in categories.values()],
    "Robustness Accuracy by Reasoning Category",
    "03_category_accuracy.png"
)


# Graph 4: Overall answer distribution

all_results = development + unseen + robustness

correct = sum(
    row["Status"] == "PASS"
    for row in all_results
)

incorrect = len(all_results) - correct

plt.figure(figsize=(8, 8))

plt.pie(
    [correct, incorrect],
    labels=["Correct", "Incorrect"],
    autopct="%1.2f%%",
    colors=["#2E8B57", "#D9534F"],
    startangle=90,
    wedgeprops={"edgecolor": "white"}
)

plt.title(
    "Overall Answer Distribution",
    fontweight="bold"
)

plt.savefig(
    OUTPUT / "04_answer_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Saved: 04_answer_distribution.png")


print("\n--- GRAPH GENERATION COMPLETE ---")
print("Total evaluated questions:", len(all_results))
print("Correct answers:", correct)
print("Incorrect answers:", incorrect)
print(f"Combined accuracy: {accuracy(all_results):.2f}%")
print("Graphs saved in:", OUTPUT)