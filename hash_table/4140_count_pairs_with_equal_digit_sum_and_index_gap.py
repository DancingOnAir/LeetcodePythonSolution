from collections import defaultdict


class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        cnt = defaultdict(int)
        res = 0
        for j, x in enumerate(nums):
            tot = 0
            while x:
                tot += x % 10
                x //= 10
            if j >= d:
                cnt[nums[j - d]] += 1
                res += cnt.get(tot, 0)
            nums[j] = tot
        return res


def test_count_pairs():
    solution = Solution()
    assert solution.countPairs([12, 21, 30, 3], d=1) == 6, ' wrong result'
    assert solution.countPairs([13, 23, 5, 31], d=2) == 1, ' wrong result'
    assert solution.countPairs([5], d=1) == 0, ' wrong result'


if __name__ == '__main__':
    test_count_pairs()
