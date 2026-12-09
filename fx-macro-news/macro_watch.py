import argparse
import datetime
import json
import urllib.request
import xml.etree.ElementTree as ET

FEEDS = [
    "https://feeds.marketwatch.com/marketwatch/marketpulse/",
    "https://www.cnbc.com/id/10000664/device/rss/rss.html",
]

KEYWORDS = [
    "fed", "fomc", "powell", "cpi", "inflation", "nfp", "payroll",
    "treasury", "yield", "dollar", "gold", "oil", "rate", "ecb", "boj"
]

def fetch_headlines(limit=25):
    items = []
    for url in FEEDS:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                xml_data = resp.read()
            root = ET.fromstring(xml_data)
            for node in root.findall(".//item")[:limit]:
                title = (node.findtext("title") or "").strip()
                pub = (node.findtext("pubDate") or "").strip()
                low = title.lower()
                hits = [k for k in KEYWORDS if k in low]
                if hits:
                    items.append({"title": title, "published": pub, "tags": hits})
        except Exception as exc:
            items.append({"error": str(exc), "feed": url})
    return items

def current_session_utc():
    hour = datetime.datetime.now(datetime.timezone.utc).hour
    if 0 <= hour < 8:
        return "Asia Session"
    if 8 <= hour < 13:
        return "London Session"
    if 13 <= hour < 17:
        return "London / New York Overlap (High Liquidity)"
    if 17 <= hour < 22:
        return "New York Session"
    return "Late NY / Rollover Window (Low Liquidity)"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbols", nargs="+", default=["XAUUSD", "EURUSD", "USDJPY"])
    args = parser.parse_args()
    out = {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "session": current_session_utc(),
        "symbols": args.symbols,
        "headlines": fetch_headlines(),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
