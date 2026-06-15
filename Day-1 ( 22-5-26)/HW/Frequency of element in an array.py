
arr = input("Enter array elements separated by spaces: ").split()
v=[]
print("Frequency of each element:")
for i in arr:
	if i not in v:
		print(i, "->", arr.count(i))
		v.append(i)