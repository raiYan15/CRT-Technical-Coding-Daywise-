# Reversing of a String without using slicing and reverse() function

s = input("Enter a string: ")
rev = ""

for ch in s:
	rev = ch + rev

print("Reversed String:", rev)