size = 10

hash_table = [{} for _ in range(size)]

keys = [21, 15, 20, 30, 40]
for key in keys:
    index = key % size
    hash_table[index].append(key)

print(hash_table)