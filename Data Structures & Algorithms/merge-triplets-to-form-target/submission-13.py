class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        best = [None] * 3
        valid = []
        for t in triplets:
            if not(t[0] > target[0] or t[1] > target[1] or t[2] > target[2]):
                valid.append(t)

        for t in valid:
            if t[0] == target and t[1] == target and t[2] == target:
                return True
            if t[0] == target[0]:
                best[0] = t[0]
            if t[1] == target[1]:
                best[1] = t[1]
            if t[2] == target[2]:
                best[2] = t[2]
            if best == target:
                return True
                
        return False