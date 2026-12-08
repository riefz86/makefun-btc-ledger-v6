#!/usr/bin/env python3
"""BTC Ledger v6: single-position dip buyer.

Strategy (see STRATEGY.md): the bot holds at most one asset at a time.
It buys an asset only after a sharp short dip in its BTC-quoted price
(4-step return at or below -1.5%), and sells when the price recovers
(+5% from entry), falls further (-2% from entry), or the position has
been held for 96 steps. Everything is decided from candles already
seen; no future data, no randomness, no network, no state carried
between runs. All comparisons use exact integer arithmetic on the
pBTC prices the harness sends, so two runs decide identically.

Parameters (all in candle steps of 15 minutes, all causal):
  dip lookback 4 steps, dip threshold -1.5% (buy)
  take-profit +5% from entry close, stop-loss -2% from entry close
  maximum hold 96 steps, then sell
  position size is always 100% of total holdings, one asset at a time
"""

import sys
import json

DIP_NUM = 985       # buy when close <= 98.5% of the close 4 steps ago
DIP_DEN = 1000
TP_NUM = 105        # sell when close >= 105% of entry
TP_DEN = 100
SL_NUM = 98         # sell when close <= 98% of entry
SL_DEN = 100
MAX_HOLD = 96       # steps
LOOKBACK = 4        # steps for the dip return


def decide(asset, close, history, state):
    """Return ("buy", 100) / ("sell", 100) / ("hold",).

    history: closes of this asset including the current candle.
    state: dict with keys "hold" (asset or None), "entry" (pBTC int),
    "entry_idx" (per-asset candle index of entry).
    """
    idx = len(history) - 1
    if state["hold"] == asset:
        entry = state["entry"]
        if (close * TP_DEN >= entry * TP_NUM
                or close * SL_DEN <= entry * SL_NUM
                or idx - state["entry_idx"] >= MAX_HOLD):
            state["hold"] = None
            return ("sell", 100)
        return ("hold", 0)
    if state["hold"] is None and len(history) > LOOKBACK:
        prev = history[-1 - LOOKBACK]
        if close * DIP_DEN <= prev * DIP_NUM:
            state["hold"] = asset
            state["entry"] = close
            state["entry_idx"] = idx
            return ("buy", 100)
    return ("hold", 0)


def main():
    closes = {"ETH": [], "SOL": [], "RAY": []}
    state = {"hold": None, "entry": 0, "entry_idx": -1}
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        action = {"action": "hold"}
        if line:
            try:
                msg = json.loads(line)
                asset = msg["asset"]
                close = int(msg["close"])
            except (ValueError, KeyError, TypeError):
                asset = None
                close = None
            if asset in closes and close is not None and close > 0:
                closes[asset].append(close)
                kind, pct = decide(asset, close, closes[asset], state)
                if kind == "buy":
                    action = {"action": "buy", "pct": pct}
                elif kind == "sell":
                    action = {"action": "sell", "pct": pct}
        out.write(json.dumps(action) + "\n")
        out.flush()


if __name__ == "__main__":
    main()
