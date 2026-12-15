func countComponents(n int, edges [][]int) int {
    par := make([]int, n)
	rank := make([]int, n)

	for i := range n{
		par[i] = i
		rank[i] = 1
	}

	find := func(n1 int) int {
		res := n1

		for res != par[res] {
			par[res] = par[par[res]]
			res = par[res]
		}
		return res
	}

	union := func(n1, n2 int) int {
		p1, p2 := find(n1), find(n2)

		if p1 == p2 {
			return 0
		}

		if rank[p1] > rank[p2] {
			par[p2] = p1
			rank[p1] += rank[p2]
		} else {
			par[p1] = p2
			rank[p2] += rank[p1]
		}

		return 1
	}

	res := n
	for _, edge := range edges {
		u, v := edge[0], edge[1]
		res -= union(u, v)
	}
	return res
}
