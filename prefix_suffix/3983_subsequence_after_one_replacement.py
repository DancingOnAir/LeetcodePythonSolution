class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        l1, l2 = len(s), len(t)
        suf = [0] * (l2 + 1)
        suf[l2] = l1
        j = l1
        for i in range(l2 -1, -1, -1):
            if s[j - 1] == t[i]:
                j -= 1
                if j == 0:
                    return True
            suf[i] = j

        pre = -1
        for i, c in enumerate(t):
            if pre + 2 == suf[i + 1]:
                return True
            if s[pre + 1] == c:
                pre += 1
        return False


def test_can_make_subsequence():
    solution = Solution()
    assert solution.canMakeSubsequence("cat", t = "chat"), 'wrong result'
    assert not solution.canMakeSubsequence("plane", t = "apple"), 'wrong result'


if __name__ == '__main__':
    test_can_make_subsequence()
