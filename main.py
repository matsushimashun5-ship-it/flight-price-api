from fastapi import FastAPI
import requests
import statistics

app = FastAPI()

def get_skyscanner_price(origin, dest):
    url = f"https://www.skyscanner.net/g/ref-api/v1/flights/{origin}/{dest}/flexible"
    r = requests.get(url).json()
    return r["cheapest_price"]

def get_history_average(origin, dest, days):
    history = [50000, 48000, 52000, 51000, 49500]
    return statistics.mean(history)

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
def check(airport: str, dest: str, days: int = 180, threshold: float = 0.5, flexible: bool = True):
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
