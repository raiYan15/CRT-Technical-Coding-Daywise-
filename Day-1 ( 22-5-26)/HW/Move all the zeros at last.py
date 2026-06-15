def move_zeros_to_end(arr):
	index = 0
	for num in arr:
		if num != 0:
			arr[index] = num
			index += 1
	while index < len(arr):
		arr[index] = 0
		index += 1
	return arr
arr = list(map(int, input("Enter array elements separated by spaces: ").split()))

print("Original array:", arr)
print("Array after moving zeros to the end:", move_zeros_to_end(arr))