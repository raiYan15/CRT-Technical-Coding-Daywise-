def nextGreaterElements(nums):
    n = len(nums)
    ans = []
    for i in range(n):
        found = -1
        for j in range(1, n):
            next_num = nums[(i + j) % n]
            if next_num > nums[i]:
                found = next_num
                break
        ans.append(found)
    return ans
print(nextGreaterElements([1, 2, 1]))
