from itertools import groupby


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        res = 0
        for _, g in groupby(nums):
            n = len(list(g))
            res += n * (n + 1) // 2
        return res


def test_extremum_ratios_sum():
    solution = Solution()
    assert solution.extremumRatioSum([2, 2, 5]) == 4, 'wrong result'
    assert solution.extremumRatioSum([4, 8]) == 2, 'wrong result'
    assert solution.extremumRatioSum([1]) == 1, 'wrong result'


if __name__ == '__main__':
    test_extremum_ratios_sum()
