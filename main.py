import os

CALL = "Bitcoin closes tomorrow at $51,400 as post-Fed spot ETF inflows convert today's $51,100 probe into a decisive break above $51,000."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CALL)

print(CALL)
print("chars:", len(CALL))
