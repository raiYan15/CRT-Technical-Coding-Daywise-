def check(nums):
    count = 0
    n = len(nums)

    for i in range(n):
        # Compare current element with next element
        if nums[i] > nums[(i + 1) % n]:
            count += 1

    return count <= 1


# Example 1
nums = [3, 4, 5, 1, 2]
print(check(nums))

# Example 2
nums = [2, 1, 3, 4]
print(check(nums))

# Example 3
nums = [1, 2, 3]
print(check(nums))