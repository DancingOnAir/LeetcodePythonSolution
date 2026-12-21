class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()
        min_idx = 0
        for i, x in enumerate(nums):
            if x < 0 and k > 0:
                nums[i] *= -1
                k -= 1

            if abs(x) <= nums[min_idx]:
                min_idx = i
        if k > 0:
            nums[min_idx] *= (-1) ** (k % 2)
        return sum(nums)


def test_largest_sum_after_negations():
    solution = Solution()
    assert solution.largestSumAfterKNegations([-2, 9, 9, 8, 4], k=5) == 32, 'wrong result'
    assert solution.largestSumAfterKNegations([4, 2, 3], k=1) == 5, 'wrong result'
    assert solution.largestSumAfterKNegations([3, -1, 0, 2], k=3) == 6, 'wrong result'
    assert solution.largestSumAfterKNegations([2, -3, -1, 5, -4], k=2) == 13, 'wrong result'


if __name__ == '__main__':
    test_largest_sum_after_negations()
