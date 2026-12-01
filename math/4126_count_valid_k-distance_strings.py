class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        return pow(26, k, MOD) * pow(25, n - k, MOD) % MOD


def test_count_valid_strings():
    solution = Solution()
    assert solution.countValidStrings(3, 1) == 16250, 'wrong result'
    assert solution.countValidStrings(3, 2) == 16900, 'wrong result'


if __name__ == '__main__':
    test_count_valid_strings()
