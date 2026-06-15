def removeDuplicates(nums):
    if len(nums) == 0:
        return 0

    write = 0

    for read in range(1, len(nums)):
        if nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write = write + 1

    return write


arr = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
k = removeDuplicates(arr)
print(k)
print(arr[:k])