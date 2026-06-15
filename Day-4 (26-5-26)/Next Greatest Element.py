def nextGreaterElements(nums):
	n = len(nums)
	res = [-1] * n
	stack = []

	for i in range(2 * n):
		cur = nums[i % n]
		while stack and nums[stack[-1]] < cur:
			idx = stack.pop()
			res[idx] = cur
		if i < n:
			stack.append(i)

	return res


if __name__ == "__main__":
	examples = [1, 2, 1]
	print("Input:", examples)
	print("Next greater elements:", nextGreaterElements(examples))