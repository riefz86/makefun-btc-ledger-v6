# BTC Ledger v6

[![BTC Ledger](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![Rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![Reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

Single-position dip buyer for the make.fun bounty
[BTC Ledger: Trade 3 Assets, Keep the Most BTC](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4).
Buys an asset after a sharp 1-hour dip (−1.5% over 4 steps), sells at
+5% recovery, −2% stop-loss, or after 96 steps. See
[STRATEGY.md](STRATEGY.md) for the full rules.

Practice window (local, kit-verified): score **1.1011 BTC**, final
**1.1434 BTC**, drawdown 3.70%, 7 trades. Below the live v5 entry
(1.2081) — this v6 is documented as not recommended for submission
while v5 is live.

Run: `python3 main.py` reads candle lines on stdin, answers one JSON
decision per line on stdout.
