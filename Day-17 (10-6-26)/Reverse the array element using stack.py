a = [10, 20, 30, 40]
stack = []
for x in a:
    stack.append(x)
for i in range(len(a)):
    a[i] = stack.pop()

print("Stack:", a)