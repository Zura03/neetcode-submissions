class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append([t, v])
        
        q = []
        heapq.heappush(q, [0, k])
        res = 0
        visit = set()

        #[[0,1], res = 0
        #[1, 2], [4, 4] res = 1, 
        #[2, 3], 
        #[3, 4]]

        while q:
            d, node = heapq.heappop(q)
            if node in visit:
                continue
            res = max(res, d)
            visit.add(node)
            for t1, nei in adj[node]:
                if nei not in visit:
                    heapq.heappush(q, [d + t1, nei])

        return res if len(visit) == n else -1