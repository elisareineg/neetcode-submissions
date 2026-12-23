import math
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # Kruskals Algorithm

        parent = list(range(len(points)))
        size = [1] * (len(points))
        weights = []

        # sort edges in non decreasing order of weight
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2) 
                weights.append((dist, i, j))

        weights.sort() 

        def find(point): # til we find root
            if parent[point] != point:
                parent[point] = find(parent[point])
            return parent[point]

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb: # cycle
                return False
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra  # attach smaller tree under larger
            size[ra] += size[rb]
            return True

        totalCost = 0
        counter = 0 # stop once we've reached all points
        for weight, i, j in weights:
            if union(i, j):
                # add mst
                totalCost += weight
                counter += 1
                if counter == len(points) - 1:
                    break

        return totalCost


        


        

