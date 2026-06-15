n = input("Enter digits: ")
digits = n.split()
total = 0

for i in digits:
    total += int(i)

print("Sum =", total)