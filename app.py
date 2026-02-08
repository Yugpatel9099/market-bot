from flask import Flask, render_template, request
import datetime
import pytz
import random

app = Flask(__name__)

# ---------- FOREX MARKET TIME ----------
def forex_market_open():
    ist = pytz.timezone("Asia/Kolkata")
    now = datetime.datetime.now(ist)
    day = now.weekday()  # 0=Mon, 6=Sun

    if day == 5:
        return False, "Saturday – Market Closed"
    if day == 6:
        return False, "Sunday – Market Closed"
    return True, "Market Open"

# ---------- FAKE DATA (DEMO SAFE) ----------
def generate_data():
    return random.randint(55, 90)

# ---------- EXPIRY LOGIC ----------
def best_expiry(timeframe, confidence):
    if timeframe == "1m":
        return "1–2 Minutes" if confidence >= 75 else "2–3 Minutes"
    if timeframe == "3m":
        return "3–5 Minutes" if confidence >= 75 else "5–7 Minutes"
    if timeframe == "5m":
        return "5–10 Minutes" if confidence >= 75 else "10–15 Minutes"
    if timeframe == "15m":
        return "15–30 Minutes" if confidence >= 75 else "30–45 Minutes"
    return "N/A"

# ---------- MAIN ----------
@app.route("/", methods=["GET", "POST"])
def index():
    status = "NO TRADE"
    reason = "Waiting"
    confidence = 0
    expiry = ""
    pair = ""
    timeframe = ""

    if request.method == "POST":
        pair = request.form.get("symbol")
        timeframe = request.form.get("timeframe")

        open_ok, msg = forex_market_open()
        if not open_ok:
            return render_template(
                "index.html",
                status="NO TRADE",
                reason=msg,
                confidence=0,
                expiry="N/A",
                pair=pair,
                timeframe=timeframe
            )

        confidence = generate_data()
        expiry = best_expiry(timeframe, confidence)

        if confidence >= 75:
            status = "TRADE OK"
            reason = "Strong Momentum"
        else:
            status = "NO TRADE"
            reason = "Weak Momentum"

    return render_template(
        "index.html",
        status=status,
        reason=reason,
        confidence=confidence,
        expiry=expiry,
        pair=pair,
        timeframe=timeframe
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

