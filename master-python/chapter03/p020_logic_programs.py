import random

PASSWORD = "py2026"                    # 1. login, 3 tries
for attempt in range(1, 4):
    if input("Password: ") == PASSWORD:
        print("Welcome!")
        break
    print(f"Wrong ({3 - attempt} left)")
else:
    print("Account locked")

random.seed(7)                  # 2. guessing (fixed seed)
secret = random.randint(1, 20)
while (guess := int(input("Guess 1-20: "))) != secret:
    print("Higher" if guess < secret else "Lower")
print("Correct!")

while True:                            # 3. menu loop
    match input("[a]dd [q]uit: ").strip().lower():
        case "a": print("Adding...")
        case "q": print("Bye"); break
        case _: print("Unknown option")
