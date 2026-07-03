# 🚀 Crypto Arbitrage & Spread CLI Tracker (Python)

**A zero-dependency (well, almost) command-line tool that fetches live BTC/USDT and ETH/USDT prices from Binance and Bitget, calculates the cross-exchange spread, and displays a beautiful color-coded table right in your terminal.**

No API keys. No registration. Just `pip install requests` and go.

---

## ✨ Features

- 📊 **Real-time price comparison** — Binance vs Bitget for BTC and ETH
- 🔥 **Spread percentage** — color-coded (green = big opportunity, yellow = moderate)
- ⚡ **Instant analysis** — tells you if there's an arbitrage opportunity
- 🎨 **Beautiful terminal UI** — ANSI colors, clean tables, no bloat
- 🔌 **No API keys needed** — uses only public endpoints

---

## 🔥 This is just the beginning

> **⚠️ This CLI tracks only 2 coins on 2 exchanges.**
>
> Want to monitor **180+ coins across 6+ exchanges** with live Order Heatmaps, Whale Trackers, P2P scanners, Funding Rate arbitrage, Volume Spike detection, and real-time alerts — all in a beautiful web interface?
>
> 👉 **Check out the full platform at [MyCoinWay.com](https://mycoinway.com)**

---

## 📦 Installation

**Requirements:** Python 3.8+ and `pip`.

```bash
# 1. Install the only dependency
pip install requests

# 2. Run the tracker
python crypto_spread_tracker.py
```

That's it. You'll see something like:

```
╔═══════════════════════════════════════════════════════════════╗
║    🚀  Crypto Arbitrage & Spread CLI Tracker v1.0           ║
║    📊  Real-time cross-exchange price monitor                ║
╚═══════════════════════════════════════════════════════════════╝

  ────────────────────────────────────────────────────────────
  Symbol       Binance             Bitget              Spread %
  ────────────────────────────────────────────────────────────
  BTC/USDT     $86,432.10          $86,421.55          0.0122%
  ETH/USDT     $2,245.67           $2,248.90           0.1437%
  ────────────────────────────────────────────────────────────
```

---

## 🧠 How it works

1. Script sends parallel GET requests to **Binance** (`/api/v3/ticker/price`) and **Bitget** (`/api/v2/spot/market/tickers`) public APIs
2. Extracts BTC/USDT and ETH/USDT prices
3. Calculates spread: `|price_a - price_b| / max(price_a, price_b) * 100`
4. Displays results in a formatted table with color-coded spread indicators
5. Shows promotional banner linking to [MyCoinWay.com](https://mycoinway.com) — the full PRO web platform

---

## 📁 Project Structure

```
github_marketing_tool/
├── crypto_spread_tracker.py   # Main CLI script
├── README.md                  # This file
└── requirements.txt           # Python dependencies
```

---

## 🚧 What's Next?

This is a **minimal, open-source teaser**. The full **MyCoinWay PRO platform** includes:

| Feature | CLI Tool | PRO Web UI |
|---------|----------|------------|
| Coins tracked | 2 | 180+ |
| Exchanges | 2 | 6+ |
| Order Book Heatmaps | ❌ | ✅ |
| Whale Tracker | ❌ | ✅ |
| P2P Scanner | ❌ | ✅ |
| Funding Rate Arbitrage | ❌ | ✅ |
| Volume Spike Detector | ❌ | ✅ |
| DEX Sniper | ❌ | ✅ |
| Real-time alerts | ❌ | ✅ |

👉 **Upgrade at [https://mycoinway.com](https://mycoinway.com)**

---

## 📄 License

MIT — free to use, modify, and share. The promotional link to [MyCoinWay.com](https://mycoinway.com) must remain intact.