import sys
import db

def main(args):
    con = db.connect()
    try:
        match args:
            case ["add", amt, cat, *day]:
                i = db.add(con, float(amt), cat.lower(),
                           day[0] if day else None)
                print(f"✓ added #{i}")
            case ["list", month]:
                for r in db.list_month(con, month):
                    cat, amt = r["category"], r["amount"]
                    print(f"#{r['id']} {r['spent_on']}",
                          f"{cat:<7}{amt:>8.2f}")
            case ["edit", i, amt]:
                ok = db.update_amount(con, int(i),
                                      float(amt))
                print("✓ updated" if ok else f"✗ no #{i}")
            case ["delete", i]:
                ok = db.delete(con, int(i))
                print("✓ deleted" if ok else f"✗ no #{i}")
            case ["report", month]:
                rows = db.report(con, month)
                for r in rows:
                    cat, total = r["category"], r["total"]
                    print(f"{cat:<7}{total:>9.2f}")
                total = sum(r["total"] for r in rows)
                print(f"{'TOTAL':<7}{total:>9.2f}")
            case _:
                print("use: add|list|edit|delete|report")
    except ValueError as err:
        print("✗", err)
    finally:
        con.close()

if __name__ == "__main__":
    main(sys.argv[1:])
