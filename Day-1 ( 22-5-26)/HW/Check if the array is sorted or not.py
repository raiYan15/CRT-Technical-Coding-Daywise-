arr = list(map(int, input("Enter nums: ").split()))

ok = True

for i in range(len(arr) - 1):
	if arr[i] > arr[i + 1]:
		ok = False
		break

if ok:
	print("Sorted")
else:
	print("Not sorted")