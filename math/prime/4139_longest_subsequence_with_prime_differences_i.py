class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        return (len(nums) + 1) // 2


def test_longest_good_subsequence():
    solution = Solution()
    assert solution.longestGoodSubsequence([5, 20, 11]) == 2, 'wrong result'
    assert solution.longestGoodSubsequence([12, 5, 10, 13, 15, 6]) == 3, 'wrong result'


if __name__ == '__main__':
    test_longest_good_subsequence()
