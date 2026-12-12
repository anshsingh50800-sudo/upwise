import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    db_path: str
    api_key: str
    debug: bool

def load_settings() -> Settings:
    key = os.environ.get("WEATHER_API_KEY")
    if not key:
        raise RuntimeError("WEATHER_API_KEY is not set")
    return Settings(
        db_path=os.environ.get("DB_PATH", "app.db"),
        api_key=key,
        debug=os.environ.get("DEBUG", "0") == "1",
    )

s = load_settings()
print(s.db_path, s.debug, s.api_key[:4] + "…")
