nums = list(map(int, input().split()))

for i in range(min(nums), max(nums)+1):
    if i not in nums:
        print("Missing element:", i)
        break