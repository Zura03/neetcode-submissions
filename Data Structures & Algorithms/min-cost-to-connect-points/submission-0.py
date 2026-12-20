class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        adj = {i : [] for i in range(N)}
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                dist = abs(x2 - x1) + abs(y2 - y1)
                adj[i].append([dist, j])
                adj[j].append([dist, i])

        q = [[0, 0]]
        res = 0
        visit = set()

        while q:
            cost, i = heapq.heappop(q)
            if i in visit:
                continue
            res += cost
            visit.add(i)
            for c, j in adj[i]:
                if j not in visit:
                    heapq.heappush(q, [c, j])
        return res