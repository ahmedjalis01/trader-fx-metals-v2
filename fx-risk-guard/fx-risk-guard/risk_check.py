import json
import os

DEFAULT_CONFIG = {
    "max_daily_loss_usd": 150.0,
    "realized_loss_today_usd": 0.0,
    "open_risk_usd": 0.0,
    "trades_today": 0,
    "max_trades_per_day": 5,
    "max_lot_per_trade": 2.0,
}

def main():
    os.makedirs("trader", exist_ok=True)
    cfg = DEFAULT_CONFIG.copy()
    if os.path.exists("trader/config.json"):
        with open("trader/config.json", "r", encoding="utf-8") as f:
            cfg.update(json.load(f))

    if not os.path.exists("trader/orders.json"):
        print(json.dumps({"error": "trader/orders.json not found"}, indent=2))
        return

    with open("trader/orders.json", "r", encoding="utf-8") as f:
        orders = json.load(f).get("orders", [])

    results = []
    projected_loss = cfg["realized_loss_today_usd"] + cfg["open_risk_usd"]
    projected_trades = cfg["trades_today"]

    for o in orders:
        reasons = []
        projected_trades += 1
        projected_loss += o.get("actual_risk_usd", 0.0)

        if o.get("lot", 0) > cfg["max_lot_per_trade"]:
            reasons.append(f"Lot {o['lot']} exceeds max_lot_per_trade {cfg['max_lot_per_trade']}")
        if projected_trades > cfg["max_trades_per_day"]:
            reasons.append(f"Trades count {projected_trades} exceeds daily limit {cfg['max_trades_per_day']}")
        if projected_loss > cfg["max_daily_loss_usd"]:
            reasons.append(
                f"Projected daily risk/loss (${projected_loss:.2f}) exceeds max_daily_loss_usd (${cfg['max_daily_loss_usd']:.2f})"
            )

        verdict = "PASS" if not reasons else "BLOCK"
        results.append({
            "symbol": o.get("symbol"),
            "side": o.get("side"),
            "lot": o.get("lot"),
            "verdict": verdict,
            "reasons": reasons,
        })

    with open("trader/risk_report.json", "w", encoding="utf-8") as f:
        json.dump({"checks": results}, f, indent=2)

    print(json.dumps({"checks": results}, indent=2))

if __name__ == "__main__":
    main()
