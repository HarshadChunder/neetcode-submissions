import heapq
import math

class Solution:
    def euclidean_dist(self, coordinates: List[int]):
        return math.sqrt(coordinates[0] ** 2 + coordinates[1] ** 2)

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = [self.euclidean_dist(point) for point in points]
        heap = [(dist, i) for i, dist in enumerate(distances)]
        heapq.heapify(heap)

        k_closest = []
        index_of_k_closest = []

        for _ in range(k):
            distance, index = heapq.heappop(heap)
            index_of_k_closest.append(index)

        for index in index_of_k_closest:
            k_closest.append(points[index])

        return k_closest
        
"""
def kClosest(self, points, k):
    heap = []
    for x, y in points:
        squared_distance = x ** 2 + y ** 2
        heapq.heappush(heap, (-squared_distance, x, y))   # negated, so the farthest is on top
        if len(heap) > k:
            heapq.heappop(heap)                           # throw away the farthest of the k + 1
    return [[x, y] for _, x, y in heap]
"""