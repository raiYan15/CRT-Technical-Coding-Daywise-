def nextGreaterElements(nums1, nums2):
    n = len(nums)
    result = []

    for i in range(n):
        next_greater = -1
        for j in range(i + 1, n):
            if nums[j] > nums[i]:
                next_greater = nums[j]
                break
        result.append(next_greater)

    return result

#input

nums = list(map(int, input("Enter the elements of the array: ").split()))

#output
print("Next greater elements:", nextGreaterElements(nums, nums))