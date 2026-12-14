import os

LINE = (
    "$44,850 by Friday: BTC just lost $47k with longs still 67% of accounts; "
    "a break of $46,650 support forces liquidations into thin December liquidity."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
