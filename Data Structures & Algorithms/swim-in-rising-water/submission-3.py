class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        q = [[grid[0][0], 0, 0]]
        visit = set((0, 0))

        while q:
            h, r, c = heapq.heappop(q)
            if r == N - 1 and c == N - 1:
                return h
            for dr, dc in directions:
                rr, cc = r + dr, c + dc
                if rr not in range(N) or cc not in range(N) or (rr, cc) in visit:
                    continue
                heapq.heappush(q, [max(h, grid[rr][cc]), rr, cc])
                visit.add((rr, cc))
