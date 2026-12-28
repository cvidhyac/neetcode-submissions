class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minheap = []
        for i, j in points:
            distance = (i ** 2) + (j ** 2)
            minheap.append([distance, i, j])

        heapq.heapify(minheap)
        k_closest = []

        while k > 0:
            distance, i, j = heapq.heappop(minheap)
            k_closest.append([i, j])
            k -= 1

        return k_closest

