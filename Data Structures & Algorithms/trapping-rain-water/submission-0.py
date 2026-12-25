class Solution:
    def trap(self, height: List[int]) -> int:

        # water depends on tallest bar to the left and tallest bar to the right: prefix & suffix

        prefix = [0] * len(height) # max from left to right
        suffix = [0] * len(height) # max from right to left
        prefixMax = 0
        suffixMax = 0
        # amount of water at any index: min(height[l], height[r]) - height[i]

        for i in range(len(height)): # prefix
            if height[i] > prefixMax:
                prefixMax = height[i]
            prefix[i] = prefixMax

        for i in range(len(height) -1, -1, -1): # suffix
            if suffixMax < height[i]:
                suffixMax = height[i]
            suffix[i] = suffixMax

        trapped = 0 # total water trapped

        for i in range(len(height)):
            trapped += min(prefix[i], suffix[i]) - height[i]

        return trapped