import os
import requests

# read the key from the environment, never hard-code it
API_KEY = os.environ.get("SHOP_API_KEY", "demo-key")
req = requests.Request(
    "GET", "https://api.example.com/v1/orders",
    params={"status": "paid", "page": 2},
    headers={"Authorization": f"Bearer {API_KEY}",
             "Accept": "application/json"},
).prepare()                           # build, do not send
print(req.method, req.url)
print(req.headers["Authorization"][:12] + "…")
