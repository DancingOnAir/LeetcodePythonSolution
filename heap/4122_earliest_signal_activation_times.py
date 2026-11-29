from heapq import heappop, heappush


class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        g = [[] for _ in range(n)]
        for u, v, delay in edges:
            g[u].append((v, delay))

        res = [-1] * n
        hp = [(0, 0)]
        requiredSignals[0] = 1
        while hp:
            t, u = heappop(hp)
            requiredSignals[u] -= 1
            if requiredSignals[u] != 0:
                continue
            res[u] = t
            for v, delay in g[u]:
                heappush(hp, (t + delay, v))
        return res


def test_earliest_activation_times():
    solution = Solution()
    assert solution.earliestActivationTimes(3, edges=[[0, 1, 1], [0, 2, 1]], requiredSignals=[1, 1, 2]) == [0, 1,
                                                                                                            -1], 'wrong result'
    assert solution.earliestActivationTimes(4, edges=[[0, 1, 1], [0, 2, 1], [1, 3, 2], [2, 3, 2]],
                                            requiredSignals=[3, 1, 1, 2]) == [0, 1, 1, 3], 'wrong result'
    assert solution.earliestActivationTimes(4, edges=[[0, 1, 2], [1, 2, 3], [0, 2, 5], [2, 3, 1]],
                                            requiredSignals=[3, 1, 2, 1]) == [0, 2, 5, 6], 'wrong result'
    assert solution.earliestActivationTimes(4, edges=[[0, 1, 2], [1, 0, 1], [1, 2, 1], [2, 3, 1], [3, 2, 1]],
                                            requiredSignals=[3, 1, 2, 1]) == [0, 2, -1, -1], 'wrong result'


if __name__ == '__main__':
    test_earliest_activation_times()
