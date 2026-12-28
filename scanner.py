import os
import yfinance as yf
import requests

TICKER = "QQQ"
BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send_telegram(msg: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": msg}, timeout=10)

def main():
    send_telegram("בדיקה: החיבור לטלגרם תקין.")
    # מורידים שנה אחורה כדי שיהיו לפחות 150 ימי מסחר
    df = yf.download(TICKER, period="1y", interval="1d", progress=False)
    close = df["Close"].squeeze()

    sma_20 = close.rolling(20).mean()
    sma_150 = close.rolling(150).mean()

    prev_close, curr_close = close.iloc[-2], close.iloc[-1]
    prev_sma20, curr_sma20 = sma_20.iloc[-2], sma_20.iloc[-1]
    prev_sma150, curr_sma150 = sma_150.iloc[-2], sma_150.iloc[-1]

    alerts = []

    if prev_close <= prev_sma20 and curr_close > curr_sma20:
        alerts.append(f"📈 {TICKER} חצה את SMA 20 כלפי מעלה!")

    if prev_close <= prev_sma150 and curr_close > curr_sma150:
        alerts.append(f"🚀 {TICKER} חצה את SMA 150 כלפי מעלה!")

    if alerts:
        text = (
            "\n".join(alerts)
            + f"\n\nסגירה: ${curr_close:.2f}"
            + f"\nSMA 20: ${curr_sma20:.2f}"
            + f"\nSMA 150: ${curr_sma150:.2f}"
        )
        send_telegram(text)
    else:
        print("אין חצייה היום.")

if __name__ == "__main__":
    main()