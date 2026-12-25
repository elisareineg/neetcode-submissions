class Solution:
    def trap(self, height: List[int]) -> int:

        # water depends on tallest bar to the left and tallest bar to the right: prefix & suffix

        prefix = [0] * len(height) # max from left to right
        suffix = [0] * len(height) # max from right to left
        prefixMax = 0
        suffixMax = 0
        # amount of water at any index: min(height[l], height[r]) - height[i]

        for i in range(len(height)): # prefix
            prefixMax = max(prefixMax, height[i])
            prefix[i] = prefixMax

        for i in range(len(height) -1, -1, -1): # suffix
            suffixMax = max(suffixMax, height[i])
            suffix[i] = suffixMax

        trapped = 0 # total water trapped

        for i in range(len(height)):
            trapped += min(prefix[i], suffix[i]) - height[i]

        return trapped


    """
    Two ptr:

    l, r = 0, len(height) - 1
    leftMax = rightMax = 0
    trapped = 0

    while l <= r:
        if leftMax < rightMax:
            leftMax = max(leftMax, height[l])
            trapped += leftMax - height[l]
            l += 1
        else:
            rightMax = max(rightMax, height[r])
            trapped += rightMax - height[r]
            r -= 1

    return trapped
    """