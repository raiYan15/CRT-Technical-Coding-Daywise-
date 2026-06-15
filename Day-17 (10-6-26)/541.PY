def reverseStr(self, s, k):
    s = list(s)
    for i in range(0, len(s), 2 * k):
        stack = []
        for j in range(i, min(i + k, len(s))):
            stack.append(s[j])
        for j in range(i, min(i + k, len(s))):
            s[j] = stack.pop()
    return "".join(s)