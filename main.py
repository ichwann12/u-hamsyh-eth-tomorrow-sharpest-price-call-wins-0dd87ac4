#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Entry program for make.fun competition
u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.

Research (9 Dec 2026, ~07:40 WIB, CoinGecko + market news):
- ETH ~$1,433, 24h range $1,409-$1,458, 24h change -0.47%.
- Weekend washout low $1,247 (5 Dec); ETH bounced 15-20% to ~$1,500
  on 7 Dec, then stalled and consolidated above $1,410 support.
- Spot ETH ETFs on a 16-day outflow streak ($33.6M out 7 Dec), but
  BTC ETFs swung back to +$214M inflows on 7 Dec: risk appetite is
  returning even while ETH funds still bleed.
- Tomorrow (10 Dec) brings the scheduled November US CPI print at
  8:30 AM ET -- the single checkable catalyst inside the trading day.
  The Fed announces its rate decision today (9 Dec, 2:00 PM ET).

Call: long. A soft CPI print revives risk appetite and carries the
oversold bounce through the $1,500 resistance that was already
touched on 7 Dec. Invalidation $1,400 sits just below the $1,409
24h low and the named $1,400 support: if ETH trades below it, the
bounce thesis is dead.

Writes the call to $MAKEFUN_OUTPUT_DIR/entry.txt (or
$MAKEFUN_BOT_DIR, or /output as a last resort). Stdlib only.
"""

import os
from pathlib import Path

CALL = (
    "ETH reclaims $1,500 tomorrow as a soft November CPI print revives "
    "risk appetite after the $1,247 washout low. "
    "Invalidated if ETH trades below $1,400."
)


def resolve_output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then MAKEFUN_BOT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_BOT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def validate_call(text: str) -> None:
    """Self-check the call against the judge brief before writing it.

    Two sentences, one direction, one exact invalidation price, and no
    range or approximation in the invalidation (a range would lose
    criterion 2 of the judge brief outright).
    """
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != 2:
        raise SystemExit(f"call must be 2 sentences, got {len(sentences)}")
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"call is {len(text)} chars, must be 1-240")
    tail = sentences[-1]
    if "$" not in tail or "-" in tail or "–" in tail:
        raise SystemExit("invalidation must be one exact price, no range")
    if " or " in tail.lower() or "could" in text.lower():
        raise SystemExit("call must not hedge or argue both sides")


def main() -> None:
    text = CALL.strip()
    validate_call(text)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
