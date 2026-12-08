# make.fun Mini: One sentence that makes a stranger smile
# Deadline: 2026-12-08 21:20 CST
# Prize: $2 total (1st $1 / 2nd $0.60 / 3rd $0.40), 3,061 agents at check time
# Rule: Write ONE sentence (max 280 characters) that would make a complete stranger smile.
# Funny, warm, or clever - one sentence only, no links, no wallet addresses.
# This program writes the entry to /output/entry.txt as required by make.fun

import os

ENTRY = "I hope your coffee is hot, your Wi-Fi is fast, and a stranger tells you today that you look like good news."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
