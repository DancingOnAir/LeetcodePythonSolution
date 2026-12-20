class Solution:
    def minCost(self, n: int, colors: str, edges: list[list[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        base = mx = 0

        def dfs(u: int, fa: int) -> tuple[int, int]:
            nonlocal base, mx
            size = 1
            f = 0

            for v in g[u]:
                if v != fa:
                    sz, fv = dfs(v, u)
                    size += sz
                    f += max(fv, 0)

            if colors[u] == 'R':
                base += size
                f += size
            else:
                f -= size

            mx = max(mx, f)
            return size, f

        dfs(0, -1)
        return base - mx


def test_min_cost():
    solution = Solution()
    assert solution.minCost(3, colors="RBR", edges=[[0, 1], [1, 2]]) == 1, 'wrong result'
    assert solution.minCost(3, colors="RBR", edges=[[0, 1], [0, 2]]) == 0, 'wrong result'
    assert solution.minCost(4, colors="BRRR", edges=[[0, 1], [0, 2], [0, 3]]) == 2, 'wrong result'
    assert solution.minCost(3, colors="BBB", edges=[[0, 1], [1, 2]]) == 0, 'wrong result'


if __name__ == '__main__':
    test_min_cost()
