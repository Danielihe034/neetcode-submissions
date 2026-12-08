class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # stones.sort()
        #stones = stones[::-1]
        #l = r = 0
        #for r in range(len(stones)-1):
        #    x = stone[r]
        #    y = stone[r+1]
        #    if x < y:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            x = heapq.heappop_max(stones)
            y = heapq.heappop_max(stones)

            if x > y:
                heapq.heappush_max(stones, x - y)

        return stones[0] if stones else 0   
