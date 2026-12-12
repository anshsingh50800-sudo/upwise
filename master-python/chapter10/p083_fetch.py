import requests

def fetch_json(url, **params):
    try:
        r = requests.get(url, params=params, timeout=5)
        r.raise_for_status()               # 4xx/5xx -> error
        return r.json()
    except requests.Timeout:
        print("Timed out after 5 s")
    except requests.HTTPError as e:
        print("HTTP error:", e.response.status_code)
    except requests.ConnectionError:
        print("Could not connect")
    except ValueError:
        print("Response was not valid JSON")
    return None

data = fetch_json("https://httpbin.org/get", city="Pune")
if data:
    print(data["args"], data["url"])
fetch_json("http://localhost:9/nothing-here")      # refused
