# Find the maximum sum of a subarray of size K
arr = [2, 1, 5, 8, 3, 2]
K = 3

ms = sum(arr[:K])
cs = ms

for i in range(K, len(arr)):
    cs = cs + arr[i] - arr[i - K]
    if cs > ms:
        ms = cs
    if cs < 0:
        cs = 0

print(ms)