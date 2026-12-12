# marks.py: average and pass/fail
marks = [int(m) for m in input("Marks: ").split()]
avg = sum(marks) / len(marks)
print(f"Average: {avg:.1f}  Pass: {avg >= 40}")

# convert.py: kilometres to miles
km = float(input("Kilometres: "))
print(f"{km} km = {km * 0.621371:.2f} miles")

# clean.py: tidy a typed name
print("Hello,", input("Your name: ").strip().title())
