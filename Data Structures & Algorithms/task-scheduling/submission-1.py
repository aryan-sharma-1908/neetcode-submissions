class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        mp = Counter(tasks)
        heap = [-freq for freq in mp.values()]
        heapq.heapify(heap)
        timer = 0
        q = deque([])

        while heap or q:
            timer += 1

            if heap:
                freq = heapq.heappop(heap)                
                freq += 1
                if freq < 0:
                    q.append([timer+n,freq])
            
            if q and q[0][0] <= timer:
                heapq.heappush(heap,q.popleft()[1])

        return timer







