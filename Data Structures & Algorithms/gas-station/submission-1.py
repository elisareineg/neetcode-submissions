class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        if sum(gas) < sum(cost):
            return -1

        # for each potential start idx, check if it has enough gas to travel to i + 1
        total = 0
        res = 0 # idx
        for i in range(n):
            total += (gas[i] - cost[i])
            if total < 0:
                total = 0
                res = i + 1

        return res if res != -1 else -1