class Solution:
    def canWinNim(self, n: int) -> bool:
        return n % 4 != 0


def test_win_nim():
    assert Solution().canWinNim(4) == False
    assert Solution().canWinNim(1) == True
    assert Solution().canWinNim(2) == True


if __name__ == '__main__':
    test_win_nim()
