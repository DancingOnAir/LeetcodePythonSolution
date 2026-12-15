class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        res = 0
        return res


def test_longest_good_subsequence():
    solution = Solution()
    assert solution.longestGoodSubsequence([1, 4, 6, 10]) == 3, 'wrong result'
    assert solution.longestGoodSubsequence([1, 4, 10, 9, 6]) == 4, 'wrong result'


if __name__ == '__main__':
    test_longest_good_subsequence()
