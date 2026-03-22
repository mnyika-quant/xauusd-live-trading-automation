# ============================================================
# XAUUSD.sd LIVE TRADING AUTOMATION
# Wave and Code — Elliott Wave RSI Systematic Framework
#
# WAVE STRUCTURE — ABC ZIGZAG:
#   Wave A:  5,602.225 → 4,402.38  (-1,199.845 pts)
#   Wave B:  4,402.38  → 5,419.660 (ABC Zigzag — Ending Diagonal)
#   Wave C:  5,419.660 → In progress
#
# KEY LEVELS:
#   Wave C = 0.618 Wave A:   4,678.376  Already exceeded
#   Wave C below Wave A end: 4,402.38   Alternative entry condition
#   Wave C = Wave A target:  4,219.815  Primary entry level
#   Invalidation:            3,907.855  Wave C = 1.26 Wave A
#   Full target:             5,602.225  Wave A origin
#
# TRADE FRAMEWORK:
#   Direction:     LONG — BUY
#   Trades:        3 simultaneous at 0.01 lots each
#   Risk:          5% per trade = $19.10
#   Stop:          Entry - 19.10 price units
#   Target:        5,602.225
#   Entry trigger: RSI crosses above RSI MA
#   Entry condition 1: Price at or below 4,219.815 (Wave C = Wave A)
#   Entry condition 2: Price below 4,402.38 AND RSI crosses above MA
#   Invalidation:  Price closes below 3,907.855
#   Effective date: 23 March 2026
#
# BROKER:        Equiti UAE
# ACCOUNT:       1012318197
# SYMBOL:        XAUUSD.sd
# CAPITAL:       $382.09
# ============================================================

import MetaTrader5 as mt5
import pandas as pd
import numpy as np
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# ACCOUNT CREDENTIALS
# ============================================================
LOGIN    = 1012318197
SERVER   = "EquitiSecurities-Live"
PASSWORD = "Havatigone@17" 

# ============================================================
# EMAIL ALERTS
# ============================================================
EMAIL_ADDRESS  = "munyacountry@gmail.com"
EMAIL_PASSWORD = "ious wzos ntat qgog"
  # Replace with Gmail app password

def send_alert(subject, message):
    try:
        msg            = MIMEMultipart()
        msg['From']    = EMAIL_ADDRESS
        msg['To']      = EMAIL_ADDRESS
        msg['Subject'] = f'XAUUSD LIVE ALERT — {subject}'
        body = f"""
Wave and Code — XAUUSD Live Trade Alert
{message}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FRAMEWORK REFERENCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Wave C = Wave A target:  4,219.815
Alternative entry:       4,402.38
Invalidation:            3,907.855
Full target:             5,602.225
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Wave and Code | waveandcode.substack.com
        """
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, msg.as_string())
        server.quit()
        print(f'Alert sent: {subject}')
    except Exception as e:
        print(f'Alert failed — check Gmail app password: {e}')

# ============================================================
# MANUAL OVERRIDE SECTION
# Update these values as wave count evolves
# Changes take effect on the next 60 second check
# Set None to use automatic calculation
# ============================================================

MANUAL_STOP_LOSS    = None        # e.g. 4200.00 — overrides automatic stop
MANUAL_TAKE_PROFIT  = None        # e.g. 5200.00 — overrides default target
MANUAL_INVALIDATION = 3907.855    # Update if wave count evolves
ALLOW_NEW_ENTRIES   = True        # Set False to pause new entries

# ============================================================
# WAVE STRUCTURE LEVELS — HARDCODED
# ============================================================
WAVE_A_START        = 5602.225    # Wave A origin — full target
WAVE_A_END          = 4402.38     # Wave A end — alternative entry level
WAVE_B_END          = 5419.660    # Wave B end — Wave C start
WAVE_C_618          = 4678.376    # Wave C = 0.618 Wave A
WAVE_C_EQUALS_A     = 4219.815    # Wave C = Wave A — primary entry
INVALIDATION        = 3907.855    # Wave C = 1.26 Wave A — no trade
TARGET              = 5602.225    # Full target — Wave A origin

# ============================================================
# TRADE PARAMETERS
# ============================================================
SYMBOL              = "XAUUSD.sd"
TIMEFRAME           = mt5.TIMEFRAME_H4
LOT_SIZE            = 0.01
NUM_TRADES          = 3
CAPITAL             = 382.09
RISK_PERCENT        = 0.05         # 5% per trade
RISK_PER_TRADE      = CAPITAL * RISK_PERCENT  # $19.10
STOP_DISTANCE       = RISK_PER_TRADE          # 19.10 price units
EFFECTIVE_DATE      = datetime(2026, 3, 23)

# RSI settings
RSI_PERIOD          = 14
RSI_MA_PERIOD       = 14

# ============================================================
# RSI CALCULATION
# ============================================================
def calculate_rsi(prices, period=14):
    delta    = prices.diff()
    gain     = delta.where(delta > 0, 0)
    loss     = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()
    rs       = avg_gain / avg_loss
    rsi      = 100 - (100 / (1 + rs))
    return rsi

# ============================================================
# GET LIVE 4H DATA FROM MT5
# ============================================================
def get_4h_data(bars=100):
    rates = mt5.copy_rates_from_pos(SYMBOL, TIMEFRAME, 0, bars)
    if rates is None or len(rates) == 0:
        print(f"Failed to get data: {mt5.last_error()}")
        return None
    df             = pd.DataFrame(rates)
    df['time']     = pd.to_datetime(df['time'], unit='s')
    df             = df.set_index('time')
    df['RSI']      = calculate_rsi(df['close'], RSI_PERIOD)
    df['RSI_MA']   = df['RSI'].rolling(RSI_MA_PERIOD).mean()
    df['RSI_cross_above'] = (
        (df['RSI'] > df['RSI_MA']) &
        (df['RSI'].shift(1) <= df['RSI_MA'].shift(1))
    )
    df['RSI_cross_below'] = (
        (df['RSI'] < df['RSI_MA']) &
        (df['RSI'].shift(1) >= df['RSI_MA'].shift(1))
    )
    return df

# ============================================================
# GET ACTIVE POSITIONS
# ============================================================
def get_active_positions():
    positions = mt5.positions_get(symbol=SYMBOL)
    if positions is None:
        return []
    return list(positions)

# ============================================================
# PLACE BUY ORDER
# ============================================================
def place_buy_order(entry_price, trade_number):
    if MANUAL_STOP_LOSS is not None:
        stop_loss   = MANUAL_STOP_LOSS
    else:
        stop_loss   = round(entry_price - STOP_DISTANCE, 2)

    if MANUAL_TAKE_PROFIT is not None:
        take_profit = MANUAL_TAKE_PROFIT
    else:
        take_profit = TARGET

    tick = mt5.symbol_info_tick(SYMBOL)
    if tick is None:
        print(f"Cannot get tick for {SYMBOL}")
        return False

    price = tick.ask

    request = {
        "action":        mt5.TRADE_ACTION_DEAL,
        "symbol":        SYMBOL,
        "volume":        LOT_SIZE,
        "type":          mt5.ORDER_TYPE_BUY,
        "price":         price,
        "sl":            stop_loss,
        "tp":            take_profit,
        "deviation":     20,
        "magic":         20260323,
        "comment":       f"WaveAndCode_T{trade_number}",
        "type_time":     mt5.ORDER_TIME_GTC,
        "type_filling":  mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)

    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"Trade {trade_number} failed: {result.retcode} — {result.comment}")
        return False
    else:
        print(f"Trade {trade_number} placed: Buy {LOT_SIZE} {SYMBOL} at {price}")
        print(f"  Stop loss:   {stop_loss}")
        print(f"  Take profit: {take_profit}")
        return True

# ============================================================
# CLOSE ALL POSITIONS
# ============================================================
def close_all_positions():
    positions = get_active_positions()
    if not positions:
        print("No active positions to close")
        return

    for position in positions:
        tick  = mt5.symbol_info_tick(SYMBOL)
        price = tick.bid

        request = {
            "action":       mt5.TRADE_ACTION_DEAL,
            "symbol":       SYMBOL,
            "volume":       position.volume,
            "type":         mt5.ORDER_TYPE_SELL,
            "position":     position.ticket,
            "price":        price,
            "deviation":    20,
            "magic":        20260323,
            "comment":      "WaveAndCode_Exit",
            "type_time":    mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }

        result = mt5.order_send(request)
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            print(f"Close failed: {result.retcode} — {result.comment}")
        else:
            print(f"Position closed: ticket {position.ticket} at {price}")

# ============================================================
# UPDATE STOP LOSS MANUALLY
# ============================================================
def update_stop_loss(new_stop):
    positions = get_active_positions()
    if not positions:
        return
    for position in positions:
        request = {
            "action":   mt5.TRADE_ACTION_SLTP,
            "symbol":   SYMBOL,
            "sl":       new_stop,
            "tp":       position.tp,
            "position": position.ticket,
        }
        result = mt5.order_send(request)
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            print(f"Stop update failed: {result.retcode}")
        else:
            print(f"Stop loss updated to {new_stop} on ticket {position.ticket}")

# ============================================================
# UPDATE TAKE PROFIT MANUALLY
# ============================================================
def update_take_profit(new_tp):
    positions = get_active_positions()
    if not positions:
        return
    for position in positions:
        request = {
            "action":   mt5.TRADE_ACTION_SLTP,
            "symbol":   SYMBOL,
            "sl":       position.sl,
            "tp":       new_tp,
            "position": position.ticket,
        }
        result = mt5.order_send(request)
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            print(f"TP update failed: {result.retcode}")
        else:
            print(f"Take profit updated to {new_tp} on ticket {position.ticket}")

# ============================================================
# MAIN AUTOMATION LOOP
# Runs continuously checking every 60 seconds
# ============================================================
def run_automation():
    print("=" * 55)
    print("  WAVE AND CODE — XAUUSD LIVE AUTOMATION")
    print("=" * 55)
    print(f"  Symbol:          {SYMBOL}")
    print(f"  Capital:         ${CAPITAL:.2f}")
    print(f"  Risk/trade:      ${RISK_PER_TRADE:.2f} (5%)")
    print(f"  Stop distance:   {STOP_DISTANCE:.2f} points")
    print(f"  Wave C = A:      {WAVE_C_EQUALS_A}")
    print(f"  Alt entry:       {WAVE_A_END}")
    print(f"  Target:          {TARGET}")
    print(f"  Invalidation:    {INVALIDATION}")
    print(f"  Effective:       23 March 2026")
    print("=" * 55)
    print()

    entries_fired = False
    last_bar_time = None
    alerts_sent   = set()

    while True:
        try:
            df = get_4h_data(bars=100)
            if df is None:
                print("Waiting for data...")
                time.sleep(60)
                continue

            current_bar     = df.index[-1]
            current_close   = df['close'].iloc[-1]
            current_rsi     = df['RSI'].iloc[-1]
            current_rsi_ma  = df['RSI_MA'].iloc[-1]
            rsi_cross_above = df['RSI_cross_above'].iloc[-1]
            rsi_cross_below = df['RSI_cross_below'].iloc[-1]
            now             = datetime.now()

            active_invalidation = MANUAL_INVALIDATION if MANUAL_INVALIDATION else INVALIDATION

            positions = get_active_positions()

            print(f"[{now.strftime('%Y-%m-%d %H:%M')}] "
                  f"Price: {current_close:.2f} | "
                  f"RSI: {current_rsi:.2f} | "
                  f"RSI MA: {current_rsi_ma:.2f} | "
                  f"Positions: {len(positions)}")

            # ── INVALIDATION CHECK ──
            if current_close < active_invalidation:
                if 'invalidation' not in alerts_sent:
                    send_alert(
                        'INVALIDATION BREACHED',
                        f'Price {current_close:.2f} below {active_invalidation}\n'
                        f'Wave C exceeded 1.26 x Wave A\n'
                        f'NO NEW TRADES — reassess wave count immediately'
                    )
                    alerts_sent.add('invalidation')
                print(f"  ⚠ INVALIDATION BREACHED — no entries")
                time.sleep(60)
                continue

            # ── ENTRY CONDITIONS ──
            # Condition 1: Price at or below Wave C = Wave A at 4,219.815
            # Condition 2: Price below Wave A end 4,402.38
            # Both require RSI cross above MA and date on or after 23 March 2026

            price_condition = (
                current_close <= WAVE_C_EQUALS_A or
                current_close < WAVE_A_END
            )

            date_condition = now >= EFFECTIVE_DATE

            if (not entries_fired
                    and ALLOW_NEW_ENTRIES
                    and len(positions) == 0
                    and price_condition
                    and date_condition
                    and rsi_cross_above
                    and current_bar != last_bar_time):

                print()
                print("=" * 55)
                print("  RSI CROSS ABOVE MA — FIRING 3 BUY ORDERS")
                print("=" * 55)

                success_count = 0
                for trade_num in range(1, NUM_TRADES + 1):
                    tick = mt5.symbol_info_tick(SYMBOL)
                    if place_buy_order(tick.ask, trade_num):
                        success_count += 1
                    time.sleep(1)

                if success_count > 0:
                    entries_fired = True
                    last_bar_time = current_bar
                    tick          = mt5.symbol_info_tick(SYMBOL)
                    send_alert(
                        f'{success_count} BUY ORDERS EXECUTED',
                        f'Entry price:    {tick.ask:.2f}\n'
                        f'Lots per trade: {LOT_SIZE}\n'
                        f'Total lots:     {LOT_SIZE * success_count:.2f}\n'
                        f'Stop loss:      {tick.ask - STOP_DISTANCE:.2f}\n'
                        f'Take profit:    {TARGET}\n'
                        f'Risk per trade: ${RISK_PER_TRADE:.2f} (5%)\n'
                        f'Trades placed:  {success_count} of {NUM_TRADES}'
                    )

            # ── EXIT — RSI CROSSES BELOW MA ──
            if entries_fired and len(positions) > 0 and rsi_cross_below:
                print()
                print("RSI CROSSED BELOW MA — CLOSING ALL POSITIONS")
                close_all_positions()
                entries_fired = False
                send_alert(
                    'RSI EXIT — ALL POSITIONS CLOSED',
                    f'Exit price:  {current_close:.2f}\n'
                    f'RSI crossed below MA\n'
                    f'Check MT5 for final P&L'
                )

            # ── APPLY MANUAL OVERRIDES IF SET ──
            if MANUAL_STOP_LOSS is not None and len(positions) > 0:
                update_stop_loss(MANUAL_STOP_LOSS)

            if MANUAL_TAKE_PROFIT is not None and len(positions) > 0:
                update_take_profit(MANUAL_TAKE_PROFIT)

            time.sleep(60)

        except KeyboardInterrupt:
            print()
            print("Automation stopped — Ctrl+C pressed")
            mt5.shutdown()
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(60)
            continue

# ============================================================
# RUN
# ============================================================
if not mt5.initialize():
    print(f"MT5 connection failed: {mt5.last_error()}")
else:
    print("MT5 connected successfully")
    mt5.symbol_select(SYMBOL, True)
    run_automation()