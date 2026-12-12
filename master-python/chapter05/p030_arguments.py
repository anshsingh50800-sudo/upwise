def book_ticket(name, seat="Economy", meal=False):
    return f"{name}: {seat}, meal={meal}"

print(book_ticket("Asha"))                  # defaults
print(book_ticket("Ravi", "Business"))      # positional
print(book_ticket(meal=True, name="Meera")) # keyword
