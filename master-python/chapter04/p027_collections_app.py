contacts = {}                       # name -> details

def add_contact(name, phone, tags):
    contacts[name] = {"phone": phone, "tags": set(tags)}

add_contact("Asha", "98200 11111", ["work", "python"])
add_contact("Ravi", "98200 22222", ["family"])
add_contact("John", "98200 33333", ["work"])
work = sorted(name for name, info in contacts.items()
              if "work" in info["tags"])
print("Work contacts:", work)

inventory = [("pen", 40, 10.0), ("book", 3, 120.0),
             ("bag", 0, 650.0)]
low = [name for name, qty, _ in inventory if qty < 5]
value = sum(qty * price for _, qty, price in inventory)
print("Reorder:", low)
print(f"Stock value: ₹{value:,.2f}")
