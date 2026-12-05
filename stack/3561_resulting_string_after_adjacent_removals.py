class Solution:
    def resultingString(self, s: str) -> str:
        stk = []
        for i, c in enumerate(s):
            if stk:
                diff = abs(ord(stk[-1]) - ord(c))
                if diff == 1 or diff == 25:
                    stk.pop()
                    continue
            stk.append(c)
        return ''.join(stk)


def test_resulting_string():
    solution = Solution()
    assert solution.resultingString("abc") == "c", 'wrong result'
    assert solution.resultingString("adcb") == "", 'wrong result'
    assert solution.resultingString("zadb") == "db", 'wrong result'


if __name__ == '__main__':
    test_resulting_string()
