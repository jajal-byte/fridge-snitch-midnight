"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""
import os

LINE = "12:21 a.m. You ate the emergency chocolate behind the broccoli and buried the wrapper. I beeped. You said 'snitch' and closed me gently."
assert 1 <= len(LINE) <= 280, len(LINE)

os.makedirs("/output", exist_ok=True)  # grader sandbox output dir
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
