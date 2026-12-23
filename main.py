import os

ENTRY = "Bureaucracy \u2014 every click needs three forms."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
