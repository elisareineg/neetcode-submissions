class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        dist = [float("inf")] * n
        dist[src] = 0

        for _ in range(k + 1):  # k stops = k + 1 edges
            temp = dist.copy()  # write here, read from the previous pass

            for src_airport, dst_airport, price in flights:
                if dist[src_airport] + price < temp[dst_airport]:
                    temp[dst_airport] = dist[src_airport] + price

            dist = temp  # cheapest prices using at most one more edge

        return dist[dst] if dist[dst] != float("inf") else -1


        

            

