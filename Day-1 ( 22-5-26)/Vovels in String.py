# Find the vowels in a string

t = input("Enter a string: ")
v = "aeiouAEIOU"

print("Vowels in the string:")
for ch in t:
    if ch in v:
        print(ch, end=" ")