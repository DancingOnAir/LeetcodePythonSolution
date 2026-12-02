from bisect import bisect_right


class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        # dp[i][j] 表示0 .. i在情况 j 时的最大利润, 其中 j = 0,1,2: 0表示没有使用boost, 1表示上一轮选择了 boost，2表示上一轮不是 boost
        dp =[[0] * 3 for _ in range(n + 1)]
        for i, (p, r) in enumerate(zip(positions, revenue)):
            k = bisect_right(positions, p - gap, hi=i)
            k2 = bisect_right(positions, p - gap * 2, hi=i)

            dp[i + 1][0] = max(dp[i][0], dp[k][0] + r)
            dp[i + 1][1] = max(dp[i][1], dp[k2][0] + r * boost)
            dp[i + 1][2] = max(dp[i][2], dp[k][2] + r, dp[k2][1] + r)
        return max(dp[n][1], dp[n][2])


def test_max_revenue():
    solution = Solution()
    assert solution.maxRevenue([1,5,9], revenue = [2,3,4], gap = 4, boost = 2) == 10, 'wrong result'
    assert solution.maxRevenue([1,3,5], revenue = [2,6,3], gap = 2, boost = 2) == 12, 'wrong result'
    assert solution.maxRevenue([1,3,5], revenue = [2,3,2], gap = 2, boost = 2) == 7, 'wrong result'


if __name__ == '__main__':
    test_max_revenue()
