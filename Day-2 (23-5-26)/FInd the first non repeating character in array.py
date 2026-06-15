#find the first non repeating character in array

arr = [1,2,3,2,4,6]
count = {}
for i in arr:
    count[i] = count.get(i, 0) + 1
    fnr=next((i for i in arr if count[i] == 1), None)
print(fnr)