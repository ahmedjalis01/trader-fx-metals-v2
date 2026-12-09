import argparse
import json
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sl-price", type=float, default=None)
    parser.add_argument("--tp-price", type=float, default=None)
    parser.add_argument("--confirm-symbol", type=str, default=None)
    args = parser.parse_args()

    with open("trader/orders.json", "r", encoding="utf-8") as f:
        orders = json.load(f).get("orders", [])

    report = {}
    if os.path.exists("trader/risk_report.json"):
        with open("trader/risk_report.json", "r", encoding="utf-8") as f:
            for c in json.load(f).get("checks", []):
                report[c["symbol"]] = c

    tickets = []
    for o in orders:
        sym = o["symbol"]
        chk = report.get(sym, {"verdict": "UNCHECKED", "reasons": ["Run fx-risk-guard first"]})
        approved = (chk["verdict"] == "PASS" and args.confirm_symbol and args.confirm_symbol.upper() == sym)
        tickets.append({
            "platform": "MT4 / MT5",
            "symbol": sym,
            "action": o["side"].upper(),
            "volume_lots": o["lot"],
            "sl_price": args.sl_price,
            "tp_price": args.tp_price,
            "risk_usd": o["actual_risk_usd"],
            "risk_status": chk["verdict"],
            "block_reasons": chk.get("reasons", []),
            "user_confirmed": bool(approved),
        })

    print(json.dumps({"tickets": tickets}, indent=2))

if __name__ == "__main__":
    main()
