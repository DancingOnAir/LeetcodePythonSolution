class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(n ** 0.5)


def test_bulb_switcher():
    solution = Solution()
    assert solution.bulbSwitch(3) == 1, 'wrong result'
    assert solution.bulbSwitch(0) == 0, 'wrong result'
    assert solution.bulbSwitch(1) == 1, 'wrong result'


if __name__ == '__main__':
    test_bulb_switcher()
