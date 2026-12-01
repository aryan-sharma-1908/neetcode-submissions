import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        for i in range(len(nums)):
            if self.k > 0:
                heapq.heappush(self.heap,nums[i])
                self.k -= 1
            else:
                if self.heap[0] < nums[i]:
                    heapq.heappop(self.heap)
                    heapq.heappush(self.heap,nums[i])

    def add(self, val: int) -> int:
        if self.k > 0:
            heapq.heappush(self.heap,val)
            self.k -= 1
        else:
            if self.heap[0] < val:
                heapq.heappop(self.heap)
                heapq.heappush(self.heap,val)
        return self.heap[0]
