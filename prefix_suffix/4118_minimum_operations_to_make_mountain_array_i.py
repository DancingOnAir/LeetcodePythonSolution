class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        mx = max(nums) + n - 1

        def helper(arr: list[int]) -> list[list[int]]:
            dp = [[0] * mx for _ in range(n)]
            for j in range(1, mx):
                dp[0][j] = abs(arr[0] - j)
            for i in range(1, n - 1):
                pre_min = float('inf')
                for j in range(i + 1, mx):
                    pre_min = min(pre_min, dp[i - 1][j - 1])
                    dp[i][j] = pre_min + abs(arr[i] - j)
            return dp

        pre = helper(nums)
        suf = helper(nums[::-1])[::-1]

        res = float('inf')
        for i in range(1, n - 1):
            # 从左往右严格递增，j 至少是 i + 1
            # 从右往左严格递增，j 至少是 n - i
            for j in range(max(i + 1, n - i), mx):
                res = min(res, pre[i][j] + suf[i][j] - abs(nums[i] - j))
        return res


def test_min_operations():
    solution = Solution()
    assert solution.minOperations([2, 2, 3]) == 2, 'wrong result'
    assert solution.minOperations([9, 4, 9]) == 6, 'wrong result'
    assert solution.minOperations([5, 7, 7, 4]) == 1, 'wrong result'
    assert solution.minOperations([1, 2]) == -1, 'wrong result'


if __name__ == '__main__':
    test_min_operations()
