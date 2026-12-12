class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l, r = 0, 0 # window (starts at [0,0])

        while r < len(nums) - 1:
            farthest = 0
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            l = r + 1 # set left pointer to start of next boundary
            r = farthest # set r to farthest reachable
            res += 1

        return res



        """
        Top Down dp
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
        """
            