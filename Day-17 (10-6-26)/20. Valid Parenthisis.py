def isValid(self, s):
    stack = []
    bracket = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in bracket:
            if not stack or stack[-1] == bracket[char]:
                stack.pop()
            else:
                return False
        else:
            stack.append(char)
    return len(stack) == 0
                
            