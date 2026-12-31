class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        mx = max(nums)
        # dp[i][j] 表示在 nums[i] 改为 j 的情况下，从 nums[0，i]能够得到的 good array
        dp = [[0] * (mx + 2) for _ in range(n)]
        for j in range(1, nums[0]+1):
            dp[0][j] = 1
        for i in range(1, n):
            for j in range(1, nums[i]+1):
                dp[i][j] = (dp[i - 1][j - 1] + dp[i - 1][j] + dp[i - 1][j + 1]) % MOD
        return sum(dp[-1][1: nums[-1] + 1])

def test_count_good_arrays():
    solution = Solution()
    assert solution.countGoodArrays([1,100,3]) == 5, 'wrong result'
    assert solution.countGoodArrays([100,1,2]) == 4, 'wrong result'
    assert solution.countGoodArrays([2,100,2]) == 9, 'wrong result'


if __name__ == '__main__':
    test_count_good_arrays()
