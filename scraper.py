import json
import os

print("SCRIPT STARTED")

# FORCE absolute path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "sample_output.json")

reviews = [
    {
        "title": "Reliable video conferencing tool",
        "review": "Zoom provides stable video calls and is easy to use.",
        "date": "2024-02-15",
    },
    {
        "title": "Good features but pricing could improve",
        "review": "The platform works well, but premium plans are expensive.",
        "date": "2024-01-20",
    },
]

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(reviews, f, indent=2)

print("FILE WRITTEN TO:", OUTPUT_FILE)
print("✅ DONE")
