import json, sqlite3, sys
import requests

API = "https://example.com/api/quotes"    # your API

def fetch(source):
    if source.endswith(".json"):               # offline test file
        return json.load(open(source, encoding="utf-8"))
    r = requests.get(source, timeout=10)
    r.raise_for_status()
    return r.json()

SCHEMA = """CREATE TABLE IF NOT EXISTS quotes
    (id INTEGER PRIMARY KEY, quote TEXT, author TEXT)"""
UPSERT = """INSERT OR REPLACE INTO quotes
    VALUES (:id, :quote, :author)"""            # safe re-runs

def save(con, quotes):
    with con:
        con.execute(SCHEMA)
        con.executemany(UPSERT, quotes)

def report(con):
    sql = "SELECT author, COUNT(*) FROM quotes GROUP BY 1"
    for author, n in con.execute(sql):
        print(f"{author:<15} {n}")

if __name__ == "__main__":
    # test offline: python quotes_to_db.py sample.json
    source = sys.argv[1] if len(sys.argv) > 1 else API
    con = sqlite3.connect("quotes.db")
    try:
        save(con, fetch(source))
        report(con)
    except (requests.RequestException, ValueError) as e:
        print("Failed:", e)
    con.close()
