from PIL import Image
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET = BASE_DIR / "advanced_dataset"


def analyze_advanced(image_path):

    img = Image.open(image_path).convert("RGB")
    img = img.resize((800, 600))

    pixels = img.load()

    visible = []
    missing = []

    # Detect resistors in the top row
    for i in range(5):

        start = int(60 + i * 136)
        end = int(180 + i * 136)

        white_pixels = 0

        for x in range(start, min(end, 800)):
            for y in range(100, 210):

                r, g, b = pixels[x, y]

                if r > 190 and g > 190 and b > 170:
                    white_pixels += 1

        label = f"R{i + 1}"

        if white_pixels > 800:
            visible.append(label)
        else:
            missing.append(label)

    # Detect a break in the second trace
    trace_y = 240
    trace_columns = []

    for x in range(70, 730):

        found = False

        for y in range(trace_y - 12, trace_y + 13):

            r, g, b = pixels[x, y]

            if r > 140 and g > 120 and b < 150:
                found = True
                break

        trace_columns.append(found)

    longest_gap = 0
    current_gap = 0

    for found in trace_columns:

        if not found:
            current_gap += 1
            longest_gap = max(longest_gap, current_gap)
        else:
            current_gap = 0

    broken_trace = longest_gap > 15

  # Classify defects
    if missing and broken_trace:
        defect = "multiple_defects"
    elif missing:
        defect = "missing_resistor"
    elif broken_trace:
        defect = "broken_track"
    else:
        defect = "normal"
    return {
        "visible_resistors": len(visible),
        "missing_resistors": missing,
        "leftmost_resistor": visible[0] if visible else "none",
        "rightmost_resistor": visible[-1] if visible else "none",
        "trace_connected": "no" if broken_trace else "yes",
        "defect": defect
    }


def answer_question(image_path, question):
    result = analyze_advanced(image_path)
    q = question.lower().strip()

    if "classify" in q or "defect" in q:
        return result["defect"]

    elif "how many" in q and "missing" in q:
        return str(len(result["missing_resistors"]))

    elif "how many" in q and "resistor" in q:
        return str(result["visible_resistors"])

    elif "missing" in q:
        return ", ".join(result["missing_resistors"]) or "none"

    elif "leftmost" in q or "left" in q:
        return result["leftmost_resistor"]

    elif "rightmost" in q or "right" in q:
        return result["rightmost_resistor"]

    elif "broken" in q:
        return "yes" if result["trace_connected"] == "no" else "no"

    elif "connected" in q or "continuous" in q:
        return result["trace_connected"]

    else:
        return "Question not supported yet."
if __name__ == "__main__":

    image_path = DATASET / "board_001.png"

    result = analyze_advanced(image_path)

    print("\n--- ADVANCED VISUAL REASONING REPORT ---")

    for key, value in result.items():
        print(key, ":", value)

    print("\n--- INTERACTIVE QUESTION ANSWERING ---")
    print("Type exit to stop.")

    while True:

        question = input("\nAsk a PCB question: ")

        if question.lower().strip() == "exit":
            break

        answer = answer_question(image_path, question)

        print("Answer:", answer)
