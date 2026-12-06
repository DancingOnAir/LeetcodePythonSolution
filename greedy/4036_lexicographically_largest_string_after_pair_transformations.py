from string import ascii_lowercase
from bisect import bisect_right


class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        res = [None] * len(nums)
        for i, x in enumerate(nums):
            s = ['z' * (x >> 25)]
            for j in range(min(24, x.bit_length() - 1), -1, -1):
                if (x >> j) & 1:
                    s.append(ascii_lowercase[j])
            res[i] = ''.join(s)
        return res

    def largestString1(self, nums: list[int]) -> list[str]:
        m = {}
        for c in ascii_lowercase:
            m[2 ** (ord(c) - ord('a'))] = c

        keys = list(m.keys())
        res = []
        for x in nums:
            cur = ""
            while x:
                i = bisect_right(keys, x) - 1
                q, r = divmod(x, keys[i])
                cur += m[keys[i]] * q
                x = r
            res.append(cur)
        return res


def test_largest_string():
    solution = Solution()
    assert solution.largestString([2, 5, 7]) == ["b", "ca", "cba"], 'wrong result'
    assert solution.largestString([3, 9, 1]) == ["ba", "da", "a"], 'wrong result'


if __name__ == '__main__':
    test_largest_string()
