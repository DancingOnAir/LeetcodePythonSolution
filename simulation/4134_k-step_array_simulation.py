class Solution:
    def helper(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        updated = nums.copy()
        for i, x in enumerate(nums):
            if i > 0 and x > nums[i - 1]:
                updated[i] += k
            if i < n - 1 and x <= nums[i + 1]:
                updated[i] -= k
        return updated

    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        nums = self.helper(nums, 1)
        nums = self.helper(nums, k - 1)
        return nums


def test_simulate_array():
    solution = Solution()
    assert solution.simulateArray([3,1,2,4,2], k = 1) == [3,0,2,5,2], 'wrong result'
    assert solution.simulateArray([1,1,2,2], k = 2) == [-1,-1,2,2], 'wrong result'


if __name__ == '__main__':
    test_simulate_array()
