# SMR BOT V5 - LIVE DATA 9:15 to 3:15
# Nifty / Sensex / BankNifty - CE / PE AUTO

import asyncio, time
from datetime import datetime
from telegram import Bot

TELEGRAM_TOKEN = "TUZA_TOKEN"
CHAT_ID = "TUZA_CHAT_ID"
MAX_PREMIUM = 200
TARGET = 3000
LOSS = 1000

bot = Bot(token=TELEGRAM_TOKEN)
trade_today = False  # Divsat 1 ch trade

def get_live_data():
    # ITHA DHAN / ANGEL / FYERS CHA LIVE API YEIL
    # Live madhe ithun real premium yeil
    # Aata demo data
    return {
        "NIFTY": {"trend": "UP", "ce": 145, "pe": 90, "pcr": 1.1, "rsi": 55},
        "SENSEX": {"trend": "DOWN", "ce": 210, "pe": 180, "pcr": 0.7, "rsi": 72},
        "BANKNIFTY": {"trend": "UP", "ce": 140, "pe": 85, "pcr": 1.2, "rsi": 58},
    }

def check_signal(data):
    # 3 paiki best 1 shodh - Premium 200 chya aat
    for index, d in data.items():
        if d["trend"] == "UP" and d["ce"] <= MAX_PREMIUM and d["pcr"] > 1.0:
            return {"index": index, "type": "CALL", "premium": d["ce"]}
        if d["trend"] == "DOWN" and d["pe"] <= MAX_PREMIUM and d["pcr"] < 0.8:
            return {"index": index, "type": "PUT", "premium": d["pe"]}
    return None

async def main():
    global trade_today
    print("BOT V5 START - 9:15 to 3:15 Live check chalu")
    while True:
        now = datetime.now()
        # Fakt 9:15 te 3:15 madhech check kar
        if 915 <= now.hour*100+now.minute <= 1515 and not trade_today:
            data = get_live_data()
            signal = check_signal(data)
            if signal:
                emoji = "🟢" if signal["type"] == "CALL" else "🔴"
                msg = (
                    f"{emoji} LIVE SIGNAL {now.strftime('%I:%M %p')}: {signal['index']} {signal['type']}\n"
                    f"{signal['index']} {signal['type']} @ {signal['premium']}\n"
                    f"Premium 200 chya aat ✅\n"
                    f"SL: Rs.{LOSS} Loss | TARGET: Rs.{TARGET} Profit\n"
                    f"Entry Ghe - Dhan madhe BUY kar"
                )
                await bot.send_message(chat_id=CHAT_ID, text=msg)
                trade_today = True  # Aata dusra signal nahi
                print("Signal sent, aaj dusra nahi")
        await asyncio.sleep(60) # Dar 1 minitala check

asyncio.run(main())
