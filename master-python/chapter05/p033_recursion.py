def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)

def total(items):                # sum nested lists
    if not items:
        return 0                     # base case
    head, *rest = items
    sub = total(head) if isinstance(head, list) else head
    return sub + total(rest)

print(fact(3), fact(10), total([1, [2, [3, 4]], 5]))
