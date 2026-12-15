from math import isqrt

MX = 10_000_001
is_prime = [False] * 2 + [True] * (MX - 2)
for i in range(2, isqrt(MX) + 1):
    if is_prime[i]:
        for j in range(i * i, MX, i):
            is_prime[j] = False


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        dp = [1] * len(nums)
        for i, x in enumerate(nums):
            for j, y in enumerate(nums[:i]):
                if is_prime[abs(x - y)]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)


def test_longest_good_subsequence():
    solution = Solution()
    assert solution.longestGoodSubsequence([1, 4, 6, 10]) == 3, 'wrong result'
    assert solution.longestGoodSubsequence([1, 4, 10, 9, 6]) == 4, 'wrong result'


if __name__ == '__main__':
    test_longest_good_subsequence()
