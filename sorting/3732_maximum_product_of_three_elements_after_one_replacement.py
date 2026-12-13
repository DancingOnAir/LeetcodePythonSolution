class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(key=lambda x: abs(x))
        return abs(nums[-1] * nums[-2]) * 10 ** 5


def test_max_product():
    solution = Solution()
    assert solution.maxProduct([-5, 7, 0]) == 3500000, 'wrong result'
    assert solution.maxProduct([-4, -2, -1, -3]) == 1200000, 'wrong result'
    assert solution.maxProduct([0, 10, 0]) == 0, 'wrong result'


if __name__ == '__main__':
    test_max_product()
