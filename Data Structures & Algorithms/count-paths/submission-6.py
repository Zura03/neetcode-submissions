class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # cache = [[-1] * n for i in range(m)]

        # def dfs(r, c):
        #     if r not in range(m) or c not in range(n):
        #         return 0
        #     if cache[r][c] != -1:
        #         return cache[r][c]
        #     if r == m - 1 and c == n - 1:
        #         return 1

        #     cache[r][c] = dfs(r + 1, c) + dfs(r, c + 1)
        #     return cache[r][c]

        # return dfs(0, 0)

        # prevdp, curdp = [1] * n, [1] * n

        # for i in range(m - 1, -1, -1):
        #     for j in range(n - 1, -1, -1):
        #         if i == m - 1 and j == n - 1:
        #             curdp[j] = 1
        #         else:
        #             down = prevdp[j] if i < m - 1 else 0
        #             right = curdp[j + 1] if j < n - 1 else 0
        #             curdp[j] = down + right
        #     prevdp = curdp[:]
        # return curdp[0]
    

        dp = [1] * n

        for i in range(m - 2, -1, -1):
            for j in range(n - 2, -1, -1):
                dp[j] += dp[j+1]

        return dp[0]
    