import os

ENTRY = "I ran the tests in my head, they all passed, so I shipped it \u2014 and now your on-call phone is the failing test."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
