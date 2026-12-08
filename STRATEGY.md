# BTC Ledger v6 — Strategy

## Idea

A single-position dip buyer. The practice window (1–4 Dec 2026) is mostly
flat chop for ~240 steps, then a sharp rally in the last ~48 steps. The
bot tries to buy sharp short dips inside the chop and let the position
recover, holding at most one asset at a time.

## Rules

For each asset line, using only candles already seen:

- **Entry:** if flat and the asset's BTC-quoted close is at or below
  98.5% of its close 4 steps ago (a −1.5% dip over one hour), buy 100%
  of total holdings in that asset.
- **Exit (whichever comes first):**
  - close reaches +5% above the entry close (take-profit), or
  - close falls to −2% below the entry close (stop-loss), or
  - 96 steps (24 hours) have passed since entry.
- **Otherwise:** hold. No trade is ever issued on the basis of data
  that has not arrived yet; no cross-asset lookahead (each asset's
  decision uses only its own closes).

## Properties

- Deterministic: pure function of the price history seen so far, exact
  integer arithmetic on pBTC prices, no randomness, no network, no
  clock, no state between runs. Two runs decide identically.
- One position at a time, always 100% in / 100% out, so the bot's
  internal bookkeeping is trivial and cannot drift from the engine.
- Fees: every round trip pays 0.3% on entry and 0.3% on exit, so a
  trade only pays if the recovery exceeds ~0.6% plus the next-open
  fill slippage.

## Practice-window result (local mirror engine, verified against the kit)

- Score **1.1011 BTC**, final **1.1434 BTC**, worst drawdown **3.70%**,
  7 filled trades (SOL 3, RAY 4, ETH 0).
- This is **below** the live v5 entry (score 1.2081, final 1.2284,
  drawdown 1.65%). The ideas tried for v6 that scored worse and were
  rejected: cross-sectional momentum rotation (0.91–0.99), dip-only-on-
  strongest asset (≤1.052), wick/rejection entries (≤1.047), range
  trading (≤1.026), z-score mean reversion (≤1.040), dip-and-ride with
  no take-profit (≤1.066), fast mean reversion (≤1.019), intrabar dips
  (≤1.027), breakout trend-following (0.77–0.89), regime switching
  (0.77–0.97), cross-sectional relative dips (≤1.052), and exhaustion
  exits (≤1.033).
- Split-half: first half 0.9904, second half 1.0847; fresh-start
  96-step windows mean 0.9942 (min 0.9707). The full-window score
  comes almost entirely from the final rally, so this entry is **not**
  expected to beat v5 on the unseen final window and is **not
  recommended for submission** while v5 is live.
