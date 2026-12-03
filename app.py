import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from pathlib import Path
from advanced_engine import answer_question

BASE_DIR = Path(__file__).resolve().parent
DATASET = BASE_DIR / "advanced_dataset"

root = tk.Tk()
root.title("CircuitVisionBench")
root.geometry("950x850")
root.configure(bg="#eef3f8")

tk.Label(
    root,
    text="CircuitVisionBench",
    font=("Arial", 26, "bold"),
    bg="#eef3f8"
).pack(pady=10)

tk.Label(
    root,
    text="Advanced PCB Visual Reasoning System",
    font=("Arial", 15),
    bg="#eef3f8"
).pack()

images = sorted(
    p.name for p in DATASET.glob("*.png")
)

selected = tk.StringVar()

dropdown = ttk.Combobox(
    root,
    textvariable=selected,
    values=images,
    state="readonly",
    width=40
)
dropdown.pack(pady=10)

image_label = tk.Label(root, bg="#eef3f8")
image_label.pack()


def show_image(event=None):
    path = DATASET / selected.get()

    img = Image.open(path)
    img.thumbnail((560, 420))

    photo = ImageTk.PhotoImage(img)

    image_label.configure(image=photo)
    image_label.image = photo

    answer_label.config(text="")


tk.Label(
    root,
    text="Ask a question about the PCB",
    font=("Arial", 14, "bold"),
    bg="#eef3f8"
).pack(pady=8)

question_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=65
)
question_entry.pack(pady=5)


def analyze(event=None):
    question = question_entry.get().strip()

    if not question:
        answer_label.config(
            text="Please enter a question."
        )
        return

    if not selected.get():
        answer_label.config(
            text="Please select a PCB image."
        )
        return

    try:
        path = DATASET / selected.get()
        answer = answer_question(path, question)

        answer_label.config(
            text="Answer: " + str(answer)
        )

    except Exception as error:
        answer_label.config(
            text="Error: " + str(error)
        )


tk.Button(
    root,
    text="Analyze PCB",
    command=analyze,
    font=("Arial", 13, "bold"),
    bg="#1976d2",
    fg="white",
    width=20
).pack(pady=10)

answer_label = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    fg="#087830",
    bg="#eef3f8",
    wraplength=800
)
answer_label.pack(pady=10)

tk.Label(
    root,
    text="Pixel-Based Visual Reasoning Engine",
    font=("Arial", 10),
    bg="#eef3f8"
).pack(pady=5)

dropdown.bind("<<ComboboxSelected>>", show_image)
question_entry.bind("<Return>", analyze)

if images:
    dropdown.current(0)
    show_image()

root.mainloop()