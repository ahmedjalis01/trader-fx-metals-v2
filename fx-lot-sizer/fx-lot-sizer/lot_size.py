import argparse
import json
import os

def calculate_lot(balance, risk_pct, stop_pips, pip_value_per_lot):
    if stop_pips <= 0 or pip_value_per_lot <= 0:
        raise ValueError("stop_pips and pip_value_per_lot must be positive numbers.")
    risk_amount = balance * (risk_pct / 100.0)
    raw_lot = risk_amount / (stop_pips * pip_value_per_lot)
    # تقريب للأسفل إلى أقرب 0.01 لوت لتفادي تجاوز مبلغ المخاطرة
    lot = max(0.01, (int(raw_lot * 100) / 100.0))
    actual_risk = round(lot * stop_pips * pip_value_per_lot, 2)
    return round(risk_amount, 2), lot, actual_risk

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--balance", type=float, default=5000.0)
    parser.add_argument("--risk-pct", type=float, default=1.0)
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", choices=["buy", "sell"], required=True)
    parser.add_argument("--stop-pips", type=float, required=True)
    parser.add_argument("--pip-value", type=float, default=10.0)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    budget_risk, lot, actual_risk = calculate_lot(
        args.balance, args.risk_pct, args.stop_pips, args.pip_value
    )
    order = {
        "symbol": args.symbol.upper(),
        "side": args.side,
        "lot": lot,
        "stop_pips": args.stop_pips,
        "target_risk_usd": budget_risk,
        "actual_risk_usd": actual_risk,
        "status": "PROPOSED",
    }

    if args.write:
        os.makedirs("trader", exist_ok=True)
        with open("trader/orders.json", "w", encoding="utf-8") as f:
            json.dump({"orders": [order]}, f, indent=2)

    print(json.dumps(order, indent=2))

if __name__ == "__main__":
    main()
