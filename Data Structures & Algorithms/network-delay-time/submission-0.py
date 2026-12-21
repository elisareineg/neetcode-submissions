import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # dikjstras
        adj = defaultdict(list)
        distances = [float("inf")] * (n + 1) # set distances to inf (range 1 to n)
        distances[k] = 0 # set start distance to 0 

        for node in times:
            src, target, time = node
            adj[src].append((target, time)) # can have multiple times

        heap = [(0, k)] # distance, node
        
        while heap:
            curr_dist, curr_node = heapq.heappop(heap)
            if curr_dist > distances[curr_node]:
                continue

            for nbr, time in adj[curr_node]:
                newDist = curr_dist + time

                if newDist < distances[nbr]:
                    distances[nbr] = newDist
                    heapq.heappush(heap, (newDist, nbr))

        # check for any unvisited nodes
        for n in distances[1:]:
            if n == float('inf'):
                return -1

        return max(distances[1:]) # max means when the last node recieves the signal
            

