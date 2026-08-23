from fastapi import FastAPI

app = FastAPI()

def get_skyscanner_price(origin, dest):
    # ダミーの最安値（動作確認用）
    dummy_prices = {
        "LAX": 42800,
        "SFO": 58200,
        "SEA": 71900,
        "LAS": 39900,
        "HNL": 58200,
        "SIN": 22300,
        "BKK": 31400,
        "TPE": 19800,
        "ICN": 12900,
        "KUL": 27500,
        "LHR": 88900,
        "CDG": 92300,
        "FRA": 71900,
        "AMS": 89200,
        "ZRH": 95800
    }
    return dummy_prices.get(dest, 50000)

def get_history_average(origin, dest, days):
    # ダミーの180日平均（動作確認用）
    return 80000

def judge(price, avg, threshold):
    if price <= avg * threshold:
        return "異常値"
    return "通常"

def comment(price, avg):
    if price <= avg * 0.5:
        return "強い値崩れ（180日平均の半額以下）"
    if price < avg:
        return "平均より少し安い"
    if price > avg * 1.2:
        return "高値圏"
    return "平均付近"

@app.get("/check")
def check(airport: str, dest: str, days: int = 180, threshold: float = 0.5):
    airports = airport.split(",")
    dests = dest.split(",")

    result = ""

    for ap in airports:
        result += f"*{ap}*\n```\n"
        for d in sorted(dests):
            price = get_skyscanner_price(ap, d)
            avg = get_history_average(ap, d, days)
            status = judge(price, avg, threshold)
            cm = comment(price, avg)
            result += f"{d}: ¥{price:,}（{status}） – {cm}\n"
        result += "```\n\n"

    return result
