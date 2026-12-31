import os
import yfinance as yf
import requests

TICKER = "QQQ"
BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send_telegram(msg: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    r = requests.post(url, json={"chat_id": CHAT_ID, "text": msg}, timeout=10)
    print("Telegram status:", r.status_code, r.text)

def main():
    send_telegram("בדיקה: הקוד והטוקן החדש עובדים!")
    df = yf.download(TICKER, period="1y", interval="1d", progress=False)
    close = df["Close"].squeeze()

    sma_150 = close.rolling(150).mean()

    prev_close, curr_close = close.iloc[-2], close.iloc[-1]
    prev_sma150, curr_sma150 = sma_150.iloc[-2], sma_150.iloc[-1]

    if prev_close <= prev_sma150 and curr_close > curr_sma150:
        msg = (
            f"🟢 {TICKER} חצה את SMA 150 כלפי מעלה!\n"
            f"סגירה: ${curr_close:.2f}\n"
            f"SMA 150: ${curr_sma150:.2f}"
        )
        send_telegram(msg)

    elif prev_close >= prev_sma150 and curr_close < curr_sma150:
        msg = (
            f"🔴 {TICKER} חצה את SMA 150 כלפי מטה!\n"
            f"סגירה: ${curr_close:.2f}\n"
            f"SMA 150: ${curr_sma150:.2f}"
        )
        send_telegram(msg)

    else:
        print(
            f"אין חצייה היום. סגירה: ${curr_close:.2f}, SMA 150: ${curr_sma150:.2f}"
        )

if __name__ == "__main__":
    main()
