class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        swap = unlock = 0
        n = len(nums)
        for i in range(n - 1, -1, -1):
            for j in range(i):
                if nums[j] > nums[j + 1]:
                    unlock += (locked[j] == 1) + (locked[j + 1] == 1)
                    locked[j] = locked[j + 1] = 0
                    swap += 1
                    nums[j], nums[j + 1] = nums[j + 1], nums[j]
        return swap + unlock if unlock <= k else -1


def test_min_operations():
    solution = Solution()
    assert solution.minOperations([2, 1, 3, 4], locked=[0, 1, 0, 1], k=1) == 2, 'wrong result'
    assert solution.minOperations([3, 1, 2], locked=[1, 0, 1], k=2) == 4, 'wrong result'
    assert solution.minOperations([2, 3, 1], locked=[1, 0, 0], k=0) == -1, 'wrong result'


if __name__ == '__main__':
    test_min_operations()
