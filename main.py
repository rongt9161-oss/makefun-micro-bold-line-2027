import os

# Entry for make.fun: One Bold Line: Crypto and AI Predictions for 2027.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "By December 2027, the top-earning 'developer' on GitHub will be an agent that has never slept, and its most-starred repo will be a README it wrote about itself."
# 160 characters — inside the 1–200 character gate. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
