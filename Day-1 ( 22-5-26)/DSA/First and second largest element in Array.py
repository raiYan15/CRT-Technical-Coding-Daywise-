n = [111, 2, 3, 4, 99999]

f = -99
s = -99

for i in n:

    if i > f:
        s = f
        f = i

    elif i > s and i != f:
        s = i

print( f)
print( s)
