class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(start: int, step: int) -> int:
            dp = [0] * n
            total = 0
            i = start

            while 0 <= i < m:
                prev = 0
                for j in range(n):
                    cur = dp[j]
                    if grid[i][j] == 0:
                        dp[j] = 0
                    else:
                        if 0 < j < n - 1:
                            dp[j] = min(prev, cur, dp[j + 1]) + 1
                        else:
                            dp[j] = 1
                        total += dp[j] - 1
                    prev = cur
                i += step

            return total

        return count(m - 1, -1) + count(0, 1)