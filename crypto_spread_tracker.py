#!/usr/bin/env python3
"""
Crypto Arbitrage & Spread CLI Tracker
======================================
Fetches live BTC/USDT and ETH/USDT prices from MEXC and OKX,
calculates the cross-exchange spread, and displays a clean terminal table.

No API keys required -- uses public endpoints only.

Author: MyCoinWay.com -- Real-time Crypto Intelligence Platform
"""

import sys
from datetime import datetime, timezone
from typing import Optional

try:
    import requests
except ImportError:
    print("[ERROR] Missing dependency: requests")
    print("   Install: pip install requests")
    sys.exit(1)

# -- ANSI color codes --
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

# -- Public API endpoints --
MEXC_TICKER_URL = "https://api.mexc.com/api/v3/ticker/price"
OKX_TICKER_URL = "https://www.okx.com/api/v5/market/tickers?instType=SPOT"
TIMEOUT = 15

# -- Symbols: canonical key -> exchanges map --
PAIRS = {
    "BTC/USDT": {"mexc_symbol": "BTCUSDT", "okx_symbol": "BTC-USDT"},
    "ETH/USDT": {"mexc_symbol": "ETHUSDT", "okx_symbol": "ETH-USDT"},
}


def fetch_mexc() -> dict[str, float]:
    try:
        r = requests.get(MEXC_TICKER_URL, timeout=TIMEOUT)
        r.raise_for_status()
        data = r.json()
        prices: dict[str, float] = {}
        for item in data:
            sym = item.get("symbol", "")
            price = item.get("price", "0")
            for display, mapping in PAIRS.items():
                if sym == mapping["mexc_symbol"]:
                    try:
                        prices[display] = float(price)
                    except (ValueError, TypeError):
                        pass
        return prices
    except requests.RequestException as e:
        print(f"  [!] MEXC: {e}")
        return {}


def fetch_okx() -> dict[str, float]:
    try:
        r = requests.get(OKX_TICKER_URL, timeout=TIMEOUT)
        r.raise_for_status()
        data = r.json()
        tickers = data.get("data", [])
        prices: dict[str, float] = {}
        for item in tickers:
            inst_id = item.get("instId", "")
            price = item.get("last", "0")
            for display, mapping in PAIRS.items():
                if inst_id == mapping["okx_symbol"]:
                    try:
                        prices[display] = float(price)
                    except (ValueError, TypeError):
                        pass
        return prices
    except requests.RequestException as e:
        print(f"  [!] OKX: {e}")
        return {}


def spread_pct(a: float, b: float) -> float:
    return abs(a - b) / max(a, b) * 100


def fmt_price(p: Optional[float]) -> str:
    if p is None:
        return f"{YELLOW}N/A{RESET}"
    if p >= 1000:
        return f"${p:,.2f}"
    if p >= 1:
        return f"${p:.4f}"
    return f"${p:.6f}"


def main() -> None:
    print()
    print(f"{BOLD}{CYAN}+{'=' * 63}+{RESET}")
    print(f"{BOLD}{CYAN}|{' ' * 2}[+]  Crypto Arbitrage & Spread CLI Tracker v1.0{' ' * 10}|{RESET}")
    print(f"{BOLD}{CYAN}|{' ' * 2}[*]  Real-time cross-exchange price monitor{' ' * 15}|{RESET}")
    print(f"{BOLD}{CYAN}+{'=' * 63}+{RESET}")
    print()

    print(f"  {BOLD}[*] Fetching live prices...{RESET}\n")

    mexc = fetch_mexc()
    okx = fetch_okx()

    if not mexc and not okx:
        print(f"\n  {YELLOW}[ERROR] Could not fetch prices from any exchange.{RESET}")
        print(f"  {YELLOW}   Check your internet connection and try again.{RESET}")

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    print(f"  {BOLD}Last updated:{RESET} {ts}\n")

    line = f"{BOLD}{CYAN}{'-' * 62}{RESET}"
    print(f"  {line}")
    print(f"  {BOLD}{'Symbol':<12} {'MEXC':<18} {'OKX':<18} {'Spread %':<12}{RESET}")
    print(f"  {line}")

    for display in PAIRS:
        mp = mexc.get(display)
        op = okx.get(display)
        sp = spread_pct(mp, op) if mp is not None and op is not None else 0.0

        sp_str = f"{sp:.4f}%"
        if sp > 1.0:
            sp_str = f"{GREEN}{sp_str} [ARB]{RESET}"
        elif sp > 0.3:
            sp_str = f"{YELLOW}{sp_str}{RESET}"

        print(f"  {display:<12} {fmt_price(mp):<18} {fmt_price(op):<18} {sp_str:<12}")

    print(f"  {line}\n")

    # Analysis
    print(f"  {BOLD}[+] Spread Analysis:{RESET}")
    for display in PAIRS:
        mp = mexc.get(display)
        op = okx.get(display)
        sp = spread_pct(mp, op) if mp is not None and op is not None else 0.0
        if sp > 0.5:
            print(f"    [!] {display}: {GREEN}{sp:.4f}%{RESET} -- Arbitrage opportunity detected!")
        elif sp > 0.2:
            print(f"    [~] {display}: {YELLOW}{sp:.4f}%{RESET} -- Moderate spread")
        else:
            print(f"    [-] {display}: {sp:.4f}% -- Tight market")
    print()

    # Promo
    print(f"  {BOLD}{YELLOW}{'=' * 62}{RESET}")
    print(f"  {BOLD}{YELLOW}[!]  Trade smarter, not harder!{RESET}")
    print()
    print(f"  {GREEN}This CLI tracks only 2 coins on 2 exchanges.{RESET}")
    print(f"  {GREEN}Want to monitor 180+ coins across 6+ exchanges{RESET}")
    print(f"  {GREEN}with live Order Heatmaps, Whale Trackers,{RESET}")
    print(f"  {GREEN}P2P scanners, and real-time alerts?{RESET}")
    print()
    print(f"  {CYAN}>>  Try the PRO Web UI at:{RESET}")
    print(f"  {BOLD}{CYAN}   https://mycoinway.com{RESET}")
    print(f"  {BOLD}{YELLOW}{'=' * 62}{RESET}")


if __name__ == "__main__":
    main()