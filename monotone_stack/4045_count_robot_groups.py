class Solution:
    def countGroups(self, position: list[int], speed: list[int], distance: int) -> int:
        res = 1
        mn = speed[-1]
        for i in range(len(speed) - 2, -1, -1):
            if speed[i] <= mn and position[i + 1] - position[i] > distance:
                res += 1
                mn = speed[i]
        return res


def test_count_groups():
    solution = Solution()
    assert solution.countGroups([1,5,6,20], speed = [4,3,2,3], distance = 1) == 2, 'wrong result'
    assert solution.countGroups([1,5,9], speed = [3,2,2], distance = 2) == 2, 'wrong result'
    assert solution.countGroups([9], speed = [8], distance = 5) == 1, 'wrong result'


if __name__ == '__main__':
    test_count_groups()
