# IntelliWatt - Dataset Preparation
# Purpose: Load and check the industrial energy Q&A dataset.

import csv
from pathlib import Path

dataset_path = Path("../dataset/intelliwatt_dataset.csv")

if not dataset_path.exists():
    print("Dataset file not found. Check the file location.")
else:
    with dataset_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    print("IntelliWatt Dataset Summary")
    print("---------------------------")
    print("Total examples:", len(rows))

    for number, row in enumerate(rows, start=1):
        prompt = row.get("prompt", "").strip()
        completion = row.get("completion", "").strip()

        if prompt and completion:
            print(f"{number}. Question: {prompt}")
            print(f"   Answer: {completion}")
        else:
            print(f"{number}. Warning: Empty question or answer")
