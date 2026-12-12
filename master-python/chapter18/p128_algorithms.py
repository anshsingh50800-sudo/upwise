def linear_search(items, target):        # O(n)
    return next((i for i, x in enumerate(items)
                 if x == target), -1)
def binary_search(items, target):        # O(log n), sorted
    lo, hi = 0, len(items) - 1
    while lo <= hi:                      # halve the range
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
def bubble_sort(a):                      # O(n²)
    a = a[:]                             # sort a copy
    for end in range(len(a) - 1, 0, -1):
        for i in range(end):             # biggest bubbles up
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
    return a
def selection_sort(a):                   # O(n²)
    a = a[:]
    for i in range(len(a)):
        m = min(range(i, len(a)), key=a.__getitem__)
        a[i], a[m] = a[m], a[i]
    return a
data = [29, 3, 17, 8, 42, 11]
s = bubble_sort(data)
assert selection_sort(data) == s   # both sorts agree
print(s, linear_search(data, 42), binary_search(s, 42))
