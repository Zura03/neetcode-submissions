func validTree(n int, edges [][]int) bool {
    if len(edges) > n - 1 {
        return false
    }

    adj := make(map[int][]int)
    for _, edge := range edges {
        u, v := edge[0], edge[1]
        adj[u] = append(adj[u], v)
        adj[v] = append(adj[v], u)
    }

    visit := make(map[int]bool)
    var dfs func(i, prev int) bool
    dfs = func(i, prev int) bool {
        if visit[i] {
            return false
        }

        visit[i] = true
        for _, nei := range adj[i] {
            if nei == prev {
                continue
            }
            if !dfs(nei, i) {
                return false
            }
        }

        return true
    }

    if dfs(0, -1) && len(visit) == n {
        return true
    }
    return false
}
