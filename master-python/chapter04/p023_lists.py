nums = [5, 3, 8]
nums.append(1)          # add at end      -> [5, 3, 8, 1]
nums.insert(0, 9)       # add at index 0  -> [9, 5, 3, 8, 1]
nums.extend([7, 2])     # add many
last = nums.pop()       # remove + return last item
nums.remove(8)          # remove first 8
print(nums, last, nums.index(3), len(nums))
print(nums[1:3], nums[-2:])
