import json

settings = {"theme": "dark", "recent": ["a.py"],
            "beta": None}

text = json.dumps(settings, indent=2)      # object -> str
print(text)
with open("settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, ensure_ascii=False)   # -> file

with open("settings.json", encoding="utf-8") as f:
    loaded = json.load(f)                  # file -> object
print(loaded == settings, type(loaded["recent"]).__name__)
