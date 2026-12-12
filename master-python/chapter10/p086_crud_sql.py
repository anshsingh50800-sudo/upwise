import sqlite3

con = sqlite3.connect("shop.db")
con.row_factory = sqlite3.Row           # rows behave like dicts
cur = con.cursor()

sql = "INSERT INTO customers (name, city) VALUES (?, ?)"
cur.execute(sql, ("John", "Goa"))
print("new id:", cur.lastrowid)

cur.execute("UPDATE customers SET city = ? WHERE name = ?",
            ("Mumbai", "Ravi"))
print("updated:", cur.rowcount)

cur.execute("DELETE FROM customers WHERE name = ?",
            ("Meera",))
con.commit()

sql = "SELECT id, name, city FROM customers ORDER BY name"
for row in cur.execute(sql):
    print(dict(row))

query = """
    SELECT c.name, COUNT(o.id) AS n, SUM(o.amount) AS total
    FROM customers c JOIN orders o ON o.customer_id = c.id
    GROUP BY c.name ORDER BY total DESC"""
print([tuple(r) for r in cur.execute(query)])
con.close()
