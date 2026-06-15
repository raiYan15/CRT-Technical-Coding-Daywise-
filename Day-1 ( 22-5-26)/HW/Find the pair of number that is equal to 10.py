arr = list(map(int, input("Enter nums: ").split()))
target = 10

seen = {}  
print("Pairs:")
for x in arr:
    comp = target - x
    if seen.get(comp, 0) > 0:
        
        for _ in range(seen[comp]):
            print(comp, x)
    seen[x] = seen.get(x, 0) + 1