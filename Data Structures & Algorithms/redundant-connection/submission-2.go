func findRedundantConnection(edges [][]int) []int {
    par := make([]int, len(edges))
	rank := make([]int, len(edges))

	for i := range len(edges) {
		par[i] = i
		rank[i] = 1
	}

	var find func(n1 int) int
	var union func(n1, n2 int) bool

	find = func(n1 int) int{
		res := n1
		for res != par[res] {
			par[res] = par[par[res]]
			res = par[res]
		}
		return res
	}

	union = func(n1, n2 int) bool {
		p1, p2 := find(n1), find(n2)
		if p1 == p2 {
			return false
		}
		if rank[p1] > rank[p2] {
			par[p2] = p1
			rank[p1] += rank[p2]
		} else {
			par[p1] = p2
			rank[p2] += rank[p1]
		}
		return true
	}

	for _, edge := range edges {
		u, v := edge[0], edge[1]
		if !union(u - 1, v - 1) {
			return []int{u, v}
		}
	}
	return []int{}
}
