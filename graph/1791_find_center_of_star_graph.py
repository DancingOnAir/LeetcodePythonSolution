class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] in edges[1]:
            return edges[0][0]
        return edges[0][1]


def test_find_center():
    solution = Solution()
    assert solution.findCenter([[1,2],[2,3],[4,2]]) == 2, 'wrong result'
    assert solution.findCenter([[1,2],[5,1],[1,3],[1,4]]) == 1, 'wrong result'


if __name__ == '__main__':
    test_find_center()
