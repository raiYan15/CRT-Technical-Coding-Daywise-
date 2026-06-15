class Solution:
    def spiralOrder(self, matrix):
        m, n = len(matrix), len(matrix[0])

        vis = [[False] * n for _ in range(m)]

        ans = []

        dr = [0, 1, 0, -1]
        dc = [1, 0, -1, 0]

        r = c = d = 0

        for _ in range(m * n):
            ans.append(matrix[r][c])
            vis[r][c] = True

            nr = r + dr[d]
            nc = c + dc[d]

            if 0 <= nr < m and 0 <= nc < n and not vis[nr][nc]:
                r, c = nr, nc
            else:
                d = (d + 1) % 4
                r += dr[d]
                c += dc[d]

        return ans