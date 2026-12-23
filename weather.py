import json
import os
import urllib.request

URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=11.80&longitude=76.00"
    "&daily=temperature_2m_max,temperature_2m_min,"
    "precipitation_probability_max,precipitation_sum"
    "&timezone=Asia%2FKolkata&forecast_days=1"
)


def main():
    webhook = os.environ["SLACK_WEBHOOK_URL"]

    with urllib.request.urlopen(URL, timeout=30) as r:
        d = json.load(r)["daily"]

    rain = d["precipitation_probability_max"][0]
    tip = "Take an umbrella ☔" if rain >= 50 else "Have a nice day 🙂"

    text = (
        f"*Good morning! Mananthavady weather, {d['time'][0]}*\n"
        f"🌡️ {d['temperature_2m_min'][0]}°C to {d['temperature_2m_max'][0]}°C\n"
        f"🌧️ Rain chance: {rain}% ({d['precipitation_sum'][0]} mm)\n"
        f"{tip}"
    )

    req = urllib.request.Request(
        webhook,
        data=json.dumps({"text": text}).encode(),
        headers={"Content-Type": "application/json"},
    )
    urllib.request.urlopen(req, timeout=30)


if __name__ == "__main__":
    main()
