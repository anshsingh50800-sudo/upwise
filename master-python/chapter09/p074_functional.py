from functools import reduce
import operator

prices = ["120", "45", "300", "8"]
nums = list(map(int, prices))
big = list(filter(lambda p: p > 50, nums))
total = reduce(operator.add, big)
print(nums, big, total)
