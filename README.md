# XAUUSD Live Trading Automation
### Elliott Wave ABC Zigzag | MT5 Python Automation | Live Account

**By Munyaradzi Nyika | Wave and Code**

Research: [waveandcode.substack.com](https://waveandcode.substack.com)
Code: [github.com/mnyika-quant](https://github.com/mnyika-quant)
Live Signals: [t.me/waveandcodesignals](https://t.me/waveandcodesignals)

---

## Overview

This repository documents the first live automated trading system 
in the Wave and Code systematic framework series. Unlike the 
previous backtests this code connects directly to a live 
MetaTrader 5 brokerage account via the Python MetaTrader5 
library and executes real trades automatically when Elliott Wave 
structure and RSI momentum conditions align simultaneously.

**This is not a backtest. This is live automated execution.**

Capital: $382.09 live account | Risk: 5% per trade | Broker: Equiti UAE

---

## Wave Structure — ABC Zigzag

| Wave | Start | End | Length |
|------|-------|-----|--------|
| Wave A | 5,602.225 | 4,402.38 | 1,199.845 pts |
| Wave B | 4,402.38 | 5,419.660 | ABC Zigzag — Ending Diagonal |
| Wave C | 5,419.660 | In progress | Target 4,219.815 |

### Why the Ending Diagonal Matters

Wave B completed as an ABC zigzag where Wave C of B developed 
as an ending diagonal. An ending diagonal signals exhaustion 
of the corrective rally and typically produces a swift sharp 
reversal back to its origin and further. This exhaustion 
combined with Wave C of the larger zigzag already exceeding 
0.618 of Wave A creates a high probability long setup.

---

## Key Levels

| Level | Price | Significance |
|-------|-------|--------------|
| Wave C = 0.618 Wave A | 4,678.376 | Already exceeded |
| Wave C below Wave A end | 4,402.38 | Alternative entry condition |
| Wave C = Wave A | 4,219.815 | Primary entry level |
| Invalidation | 3,907.855 | Wave C = 1.26 Wave A |
| Full target | 5,602.225 | Wave A origin |

---

## Trade Framework

| Parameter | Value |
|-----------|-------|
| Direction | LONG — BUY |
| Symbol | XAUUSD.sd |
| Broker | Equiti UAE |
| Capital | $382.09 live account |
| Trades | 3 simultaneous at 0.01 lots |
| Risk per trade | 5% = $19.10 |
| Stop distance | 19.10 price units from entry |
| Entry trigger | RSI crosses above RSI MA |
| Entry condition | Price below 4,402.38 or at 4,219.815 |
| Invalidation | Price closes below 3,907.855 |
| Target | 5,602.225 |
| Effective date | 23 March 2026 |

---

## Risk to Reward

| Metric | Value |
|--------|-------|
| Risk per trade | $19.10 |
| Total risk 3 trades | $57.31 |
| Points to target from 4,402 | 1,200.225 |
| Profit per trade at target | $1,200.225 |
| Total profit 3 trades | **$3,600.675** |
| Return on capital | **942%** |

---

## System Architecture
```
XAUUSD Live Automation
├── Connects to Equiti MT5 via Python MetaTrader5
├── Downloads live 4H XAUUSD.sd price data
├── Calculates RSI 14 and RSI MA 14 in real time
├── Monitors entry conditions every 60 seconds
├── Fires 3 simultaneous BUY orders at 0.01 lots
├── Stop loss: entry - 19.10 points automatic
├── Take profit: 5,602.225 automatic
├── Manual override section for wave count updates
├── Email alerts at all key events
└── RSI cross below MA triggers automatic exit
```

---

## Manual Override

The system includes a manual override section allowing 
real time adjustment of stop loss, take profit and 
invalidation levels as the wave count evolves:
```python
MANUAL_STOP_LOSS    = None       # Set e.g. 4200.00
MANUAL_TAKE_PROFIT  = None       # Set e.g. 5200.00
MANUAL_INVALIDATION = 3907.855   # Update as needed
ALLOW_NEW_ENTRIES   = True       # Set False to pause
```

---

## Requirements
```bash
pip install MetaTrader5 pandas numpy
```

MetaTrader 5 must be installed and logged into your 
broker account on the same Windows machine.

---

## Performance Status

| Metric | Value |
|--------|-------|
| Status | **ARMED — Awaiting entry conditions** |
| Effective date | 23 March 2026 |
| Current price | 4,498.17 |
| Alt entry trigger | 4,402.38 |
| Distance to trigger | 95.79 points |

*Performance metrics updated when trade closes.*

---

## Related Backtests

- [XAUUSD Elliott Wave Leading Diagonal](https://github.com/mnyika-quant/xauusd-elliott-wave-backtest) — 32.37% verified
- [BTCUSD Complex WXY](https://github.com/mnyika-quant/-btcusd-complex-wxy-backtest) — 3.90% verified
- [BTCUSD WXY Double Zigzag](https://github.com/mnyika-quant/btc-usd-elliott-wave-backtest) — verified win

---

## Disclaimer

This repository documents a live systematic trading framework 
on a real brokerage account. It is for educational and research 
purposes only and does not constitute financial advice. Trading 
involves risk. Never risk capital you cannot afford to lose.

---

*Wave and Code — where Elliott Wave structure meets systematic execution*
*waveandcode.substack.com | github.com/mnyika-quant | t.me/waveandcodesignals*