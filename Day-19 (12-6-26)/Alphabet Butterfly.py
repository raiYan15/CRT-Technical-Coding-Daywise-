n = 5
#upper
for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + j), end="")
    print(" " * (2 * (n - i)), end="")
    for j in range(i):
        print(chr(65 + j), end="")
    print()
#lower
for i in range(n, 0, -1):
    for j in range(i):
        print(chr(65 + j), end="")
    print(" " * (2 * (n - i)), end="")
    for j in range(i):
        print(chr(65 + j), end="")
    print()