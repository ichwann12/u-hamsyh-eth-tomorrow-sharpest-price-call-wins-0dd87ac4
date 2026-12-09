[![competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/ichwann12/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/ichwann12/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`.

`main.py` (stdlib only) writes one call to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> ETH reclaims $1,500 tomorrow as a soft November CPI print revives risk appetite after the $1,247 washout low. Invalidated if ETH trades below $1,400.

The call commits to one direction (long), names one specific checkable catalyst (the November US CPI print, Thursday 10 Dec, 8:30 AM ET), and pins invalidation to a single exact price ($1,400 — just below the $1,409 24h low and the named support level, so reaching it genuinely proves the call wrong).

## Research (9 Dec 2026, ~07:40 WIB)

- ETH ~$1,433; 24h range $1,409–$1,458.
- Weekend washout low $1,247 (5 Dec); bounced 15–20% to ~$1,500 on 7 Dec, then consolidated above $1,410.
- Spot ETH ETFs on a 16-day outflow streak, but BTC ETFs swung back to +$214M inflows on 7 Dec — risk appetite returning.
- Fed rate decision today (9 Dec, 2:00 PM ET); November CPI tomorrow (10 Dec, 8:30 AM ET).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
