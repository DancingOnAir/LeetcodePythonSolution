class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[False for _ in range(n)] for _ in range(m)]
        q = []
        for i, r in enumerate(grid):
            for j, mask in enumerate(r):
                if i == 0 and mask & 1 or \
                    i == m - 1 and mask & 4 or \
                    j == n - 1 and mask & 2 or \
                    j == 0 and mask & 8:
                    q.append((i, j))
                    visited[i][j] = True

        tx, ty = target
        step = 1
        # 上右下左
        dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        while q:
            tmp = q
            q = []
            for x, y in tmp:
                if x == tx and y == ty:
                    return step
                mask = grid[x][y]
                for i, (dx, dy) in enumerate(dirs):
                    nx, ny = x + dx, y + dy
                    if mask >> i & 1 and 0 <= nx < m and 0 <= ny < n and not visited[nx][ny]:
                        visited[nx][ny] = True
                        q.append((nx, ny))
            step += 1

        return -1


def test_min_steps_to_target():
    solution = Solution()
    assert solution.minStepsToTarget([[3, 12, 0], [0, 3, 8]], target=[1, 2]) == 4, 'wrong result'
    assert solution.minStepsToTarget([[6, 12], [3, 9]], target=[1, 1]) == -1, 'wrong result'
    assert solution.minStepsToTarget([[1]], target=[0, 0]) == 1, 'wrong result'


if __name__ == '__main__':
    test_min_steps_to_target()
