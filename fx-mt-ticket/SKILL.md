---
name: fx-mt-ticket
description: Build a clean MetaTrader 4/5 trade ticket from orders that passed fx-risk-guard, requiring explicit user confirmation before marking ready.
---

# FX MetaTrader Ticket Builder

1. Read `trader/orders.json` and `trader/risk_report.json`.
2. Show the ticket details clearly (Symbol, Side, Lot, Stop Loss, Take Profit, Risk USD).
3. Do NOT mark any ticket confirmed unless the user explicitly approves that exact order.
