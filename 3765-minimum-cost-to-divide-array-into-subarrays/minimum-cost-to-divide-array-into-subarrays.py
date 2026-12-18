class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        m = [0] * (n+1)
        c = [0] * (n+1)

        for i in range(n):
            m[i+1] = m[i] + nums[i]
            c[i+1] = c[i] + cost[i]


        dp = [0] + [float("inf")] * n

        for l in range(n):
            base = dp[l] + k * (c[n] - c[l])
            for r in range(l + 1, n + 1):
                candidate = base + m[r] * (c[r] - c[l])
                if candidate < dp[r]:
                    dp[r] = candidate

        return dp[n]               