"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow (11 Dec 2026)
to /output/entry.txt. Live reference, revised 10 Dec 2026, 08:20 WIB
(Finnhub/Binance 01:15 UTC): BTC $49,585, day high $51,100, day low
$46,831; 9 Dec close $49,342. BTC probed $51,100 earlier today and faded
back under $50,000 after the Fed's 9 Dec decision, with spot ETF inflows
returning. The call: post-Fed ETF inflows turn that $51,100 probe into a
decisive breakout above $51,000, closing tomorrow at $51,400.
"""
import os

CALL = (
    "Bitcoin closes tomorrow at $51,400 as post-Fed spot ETF inflows "
    "turn today's $51,100 probe into a breakout above $51,000."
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
