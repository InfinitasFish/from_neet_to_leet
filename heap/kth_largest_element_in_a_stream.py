from __future__ import annotations
from heapq import heapify, heappush, heappop


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # heapify creates min-heap by default
        self.heap = nums
        self.k = k
        heapify(self.heap)
        while len(self.heap) > k:
            heappop(self.heap)

    def add(self, val: int) -> int:
        heappush(self.heap, val)
        if len(self.heap) > self.k:
            heappop(self.heap)
        return self.heap[0]


s = KthLargest(3, [1,2,3,3])
print(s.add(3))
print(s.add(5))
print(s.add(6))
print(s.add(7))
print(s.add(8))

s = KthLargest(3, [4,5,8,2])
print(s.add(3))
print(s.add(5))
print(s.add(10))
print(s.add(9))
print(s.add(4))
