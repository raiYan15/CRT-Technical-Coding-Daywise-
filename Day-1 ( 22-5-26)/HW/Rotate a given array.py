def rotate_left(arr, k):
	if not arr:
		return arr
	k %= len(arr)
	return arr[k:] + arr[:k]


arr = list(map(int, input("Enter array elements separated by spaces: ").split()))
k = int(input("Enter number of positions to rotate left: "))

print("Original array:", arr)
print("Rotated array :", rotate_left(arr, k))