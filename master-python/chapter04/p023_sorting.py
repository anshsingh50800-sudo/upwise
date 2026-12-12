people = [("Ravi", 31), ("Anu", 24), ("Meera", 28)]
by_age = sorted(people, key=lambda p: p[1])   # new list
people.sort(key=lambda p: p[0], reverse=True) # in place
adults_over_25 = [p for p in people if p[1] > 25]
print(by_age)
print(people)
print(adults_over_25)
