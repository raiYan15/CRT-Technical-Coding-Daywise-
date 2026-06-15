
n = 4
for i in range(n):
    for j in range(n):
        print("*", end="")
    print()

n = 3
for i in range(n):
    for j in range(i + 1):
        print("*", end="")
    print()


n = 5
for i in range(n):
    for j in range(n - i):
        print("*", end="")
    print()



n = 5
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()