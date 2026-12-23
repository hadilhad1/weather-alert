import json
import os
import urllib.error
import urllib.request

URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=11.80&longitude=76.00"
    "&daily=temperature_2m_max,temperature_2m_min,"
    "precipitation_probability_max,precipitation_sum"
    "&timezone=Asia%2FKolkata&forecast_days=1"
    "&current=temperature_2m"
)


def main():
    webhook = os.environ["SLACK_WEBHOOK_URL"].strip()

    with urllib.request.urlopen(URL, timeout=30) as r:
        data = json.load(r)
    d = data["daily"]
    now = data["current"]["temperature_2m"]

    rain = d["precipitation_probability_max"][0]
    tip = "Take an umbrella ☔" if rain >= 50 else "Have a nice day 🙂"

    text = (
        f"*Good morning! Mananthavady weather, {d['time'][0]}*\n"
        f"🕚 Now: {now}°C\n"
        f"🌡️ {d['temperature_2m_min'][0]}°C to {d['temperature_2m_max'][0]}°C\n"
        f"🌧️ Rain chance: {rain}% ({d['precipitation_sum'][0]} mm)\n"
        f"{tip}"
    )

    req = urllib.request.Request(
        webhook,
        data=json.dumps({"text": text}).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        urllib.request.urlopen(req, timeout=30)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Slack error {e.code}: {e.read().decode()}")


if __name__ == "__main__":
    main()
