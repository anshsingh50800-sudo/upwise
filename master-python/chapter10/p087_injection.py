import sqlite3
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE users (name, admin)")
con.executemany("INSERT INTO users VALUES (?, ?)",
                [("asha", 0), ("root", 1)])

name = "x' OR '1'='1"                   # typed by an attacker
unsafe = f"SELECT * FROM users WHERE name = '{name}'"
print("UNSAFE:", con.execute(unsafe).fetchall())

safe = "SELECT * FROM users WHERE name = ?"
print("SAFE:  ", con.execute(safe, (name,)).fetchall())
