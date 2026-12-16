class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n          # Run lengths ending at i / starting at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        # Replace the element next to the longest run to extend it by 1 (capped at n)
        ans = min(max(left) + 1, n)
        for i in range(1, n - 1):
            # Replace nums[i] to join the run before it and the run after it
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
        return ans