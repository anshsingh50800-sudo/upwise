for i, fruit in enumerate(["mango", "kiwi"], start=1):
    print(i, fruit)
print(list(range(10, 0, -3)))

for n in range(2, 20):            # nested loop + loop-else
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break                 # not prime
    else:
        print(n, end=" ")         # runs only if no break
print()

count = 3
while count > 0:
    print("T-minus", count)
    count -= 1                    # progress: loop will end
