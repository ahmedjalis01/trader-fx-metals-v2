---
name: fx-risk-guard
description: Validate proposed FX and metals orders against daily drawdown limits, max open/daily trades, and lot caps before any execution ticket is prepared.
---

# FX Risk Guard

1. Read `trader/orders.json` and `trader/config.json`.
2. Run `python3 fx-risk-guard/risk_check.py`.
3. Any order marked `BLOCK` cannot proceed to `fx-mt-ticket` without adjusting parameters or updating limits intentionally.
