# find the first repeating element in an array

arr = [1, 2, 3, 2, 4, 6, 3]
s = set()
repeated = set()
for i in arr:
    if i in s:
        repeated.add(i)
    else:
        s.add(i)
fr = next((i for i in arr if i in repeated), None)
print(fr)