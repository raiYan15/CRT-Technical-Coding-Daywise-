n = 4
size = 2 * n - 1
for i in range(size):
    for j in range(size):
        val = min(i, j, size - 1 - i, size - 1 - j)
        ch = chr(ord('A') + n - 1 - val)
        print(ch, end=' ')
    print()


n = 4
for i in range(5, 0, -1):
        print(' '*(5 - i) + '*'*(2*i - 1))
for i in range(2, 6):
        print(' '*(5 - i) + '*'*(2*i - 1))
print()