import sqlite3

con = sqlite3.connect("shop.db")        # creates the file
con.execute("PRAGMA foreign_keys = ON")
con.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
CREATE TABLE customers (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT
);
CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    amount      REAL CHECK (amount > 0)
);
""")
with con:                               # commit or roll back
    con.executemany(
        "INSERT INTO customers (name, city) VALUES (?, ?)",
        [("Asha", "Pune"), ("Ravi", "Delhi"),
         ("Meera", "Pune")])
    con.executemany(
        "INSERT INTO orders (customer_id, amount) "
        "VALUES (?, ?)",
        [(1, 2500), (1, 900), (2, 3200)])
sql = "SELECT name FROM sqlite_master WHERE type='table'"
print([row[0] for row in con.execute(sql)])
con.close()
