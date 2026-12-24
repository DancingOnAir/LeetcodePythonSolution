from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = Counter(s)
        tot = 0
        for _, v in sorted(cnt.items(), key=lambda x: x[1], reverse=True):
            if k == 0:
                break
            tot += v
            k -= 1
        return len(s) - tot


def test_min_deletion():
    solution = Solution()
    assert solution.minDeletion("abc", k = 2) == 1, 'wrong result'
    assert solution.minDeletion("aabb", k = 2) == 0, 'wrong result'
    assert solution.minDeletion("yyyzz", k = 1) == 2, 'wrong result'


if __name__ == '__main__':
    test_min_deletion()
