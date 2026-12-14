from pathlib import Path

# Crowded longs + a support break into thin December liquidity = liquidation cascade.
LINE = "$44,850 by Friday: BTC just lost $47k with longs still 67% of accounts; a break of $46,650 support forces liquidations into thin December liquidity."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE, encoding="utf-8")
