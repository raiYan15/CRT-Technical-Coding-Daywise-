def findContentChildren(g, s):
    # Sort greed factors and cookie sizes
    g.sort()
    s.sort()

    child = 0
    cookie = 0

    
    while child < len(g) and cookie < len(s):

        
        if s[cookie] >= g[child]:
            child += 1

        cookie += 1

    return child


# Example 1
g = [1, 2, 3]
s = [1, 1]

print(findContentChildren(g, s))


# Example 2
g = [1, 2]
s = [1, 2, 3]

print(findContentChildren(g, s))