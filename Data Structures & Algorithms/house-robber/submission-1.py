class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = 0  # dp[i-2]，一開始代表「還沒有房子」
        prev1 = 0  # dp[i-1]
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1