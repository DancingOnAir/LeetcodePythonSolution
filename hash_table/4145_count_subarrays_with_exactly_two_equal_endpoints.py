from collections import Counter


class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        return len(nums) - len(set(nums))

    def countSubarrays1(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        return sum(v - 1 for v in cnt.values())


def test_count_subarrays():
    solution = Solution()
    assert solution.countSubarrays([1, 2, 1, 2, 1]) == 3, 'wrong result'
    assert solution.countSubarrays([2, 2, 2]) == 2, 'wrong result'
    assert solution.countSubarrays([1, 2, 3]) == 0, 'wrong result'


if __name__ == '__main__':
    test_count_subarrays()
