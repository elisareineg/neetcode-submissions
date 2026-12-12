class Solution:
    def jump(self, nums: List[int]) -> int:
        memo = [-1] * len(nums)

        # dp[i] = the minimum number of jumps needed to get from index i to the last index

        def dp(i):
            if i >= len(nums) - 1:
                return 0
            if memo[i] != -1:
                return memo[i]

            best = float('inf')
            for j in range(1, nums[i]+ 1):
                best = min(best, 1 + dp(i + j)) # number of jumps still needed 
            memo[i] = best
            # dp[i] = best
            return memo[i]

        return dp(0)
            