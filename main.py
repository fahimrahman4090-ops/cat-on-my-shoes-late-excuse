import os

ENTRY = 'Sorry, running 10 minutes late — my cat sat on both my shoes and looked at me like moving her would need a court order.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
