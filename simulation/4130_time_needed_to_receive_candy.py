class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        return min(numChildren // 8, (numAdults + numChildren) // 12) * 5


def test_candy_distribution():
    solution = Solution()
    assert solution.candyDistribution(9, 15) == 5, 'wrong result'
    assert solution.candyDistribution(6, 16) == 5, 'wrong result'
    assert solution.candyDistribution(7, 3) == 0, 'wrong result'


if __name__ == '__main__':
    test_solution = Solution()
