import json, os, sys
import requests

URL = "https://api.openweathermap.org/data/2.5/weather"

class WeatherError(Exception):
    pass

def get_weather(city: str, key: str) -> dict:
    params = {"q": city, "appid": key, "units": "metric"}
    try:
        r = requests.get(URL, params=params, timeout=10)
    except requests.RequestException as e:
        raise WeatherError(f"network problem: {e}") from e
    known = {401: "invalid API key", 404: "city not found"}
    if r.status_code in known:
        raise WeatherError(known[r.status_code])
    r.raise_for_status()
    return r.json()

def show(d: dict) -> None:
    m = d["main"]
    print(f"{d['name']}, {d['sys']['country']}: "
          f"{d['weather'][0]['description']}")
    print(f"  {m['temp']:.1f} °C "
          f"(feels like {m['feels_like']:.1f} °C)")
    print(f"  humidity {m['humidity']} %, "
          f"wind {d['wind']['speed']:.1f} m/s")

def main(argv) -> int:
    city = " ".join(a for a in argv if a != "--sample")
    if "--sample" in argv:                  # offline test
        show(json.load(open("sample_weather.json")))
        return 0
    key = os.environ.get("OWM_API_KEY")
    if not key:
        print("Set OWM_API_KEY first (see page 115).")
        return 1
    try:
        show(get_weather(city or "Pune", key))
    except WeatherError as e:
        print("✗", e)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
