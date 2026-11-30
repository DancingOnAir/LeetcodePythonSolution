class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)
        for x in s:
            if int(str(x)[::-1]) not in s:
                return x
        return -1


def test_find_mirror_exception():
    solution = Solution()
    assert solution.findMirrorException([19, 18, 18, 18, 91]) == 18, 'wrong result'
    assert solution.findMirrorException([7]) == -1, 'wrong result'


if __name__ == '__main__':
    test_find_mirror_exception()
