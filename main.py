"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow (11 Dec 2026)
to /output/entry.txt. Live reference at build time (10 Dec 2026, 07:25 WIB):
BTC ~$50,150 (Binance/FinnHub $50,141.7 at 00:21 UTC, +5.7% in 24h;
9 Dec close $49,342, 9 Dec range $46,830-$49,499). BTC has just broken
back above the $50,000 psychological level the day after the Fed's
9 Dec decision, with spot ETF inflows returning. The call: continuation
higher, a decisive close above the $51,000 resistance level.
"""
import os

CALL = (
    "Bitcoin closes tomorrow at $51,400 as post-Fed spot ETF inflows "
    "drive a breakout above the $51,000 resistance level."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {path}: {len(CALL)} chars")

if __name__ == "__main__":
    main()
