class Solution:
    def minOperations(self, nums: list[int]) -> int:
        pa = {}

        def find(p: int) -> int:
            if p not in pa:
                pa[p] = p
            if pa[p] != p:
                pa[p] = find(pa[p])
            return pa[p]

        res = 0
        for i in range(len(nums) // 2):
            x = find(nums[i])
            y = find(nums[-1 - i])
            if x != y:
                pa[x] = y
                res += 1
        return res


def test_min_operations():
    solution = Solution()
    assert solution.minOperations([5, 38, 26, 6, 26, 6, 41, 40]) == 3, 'wrong result'
    assert solution.minOperations([1, 2, 3, 3, 1, 4]) == 2, 'wrong result'
    assert solution.minOperations([1, 2, 3, 4, 5]) == 2, 'wrong result'
    assert solution.minOperations([3, 4, 3]) == 0, 'wrong result'


if __name__ == '__main__':
    test_min_operations()
