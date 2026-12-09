---
name: fx-lot-sizer
description: Calculate position lot size from account balance, risk percentage per trade, and stop-loss distance in pips/points, saving proposed orders to trader/orders.json.
---

# FX & Metals Lot Sizer

1. Read `trader/config.json` and `trader/signals.json` (or CLI arguments).
2. Run `python3 fx-lot-sizer/lot_size.py --symbol XAUUSD --side buy --stop-pips 250 --pip-value 1.0 --write`.
3. Never place a live order; write proposals to `trader/orders.json` for `fx-risk-guard` to validate.
