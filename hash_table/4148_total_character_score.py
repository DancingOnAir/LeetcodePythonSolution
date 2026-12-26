class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        return sum(min(word.count(ch), x) for ch, x in zip(chars, limits))


def test_calculate_score():
    solution = Solution()
    assert solution.calculateScore("aabbc", chars="abc", limits=[2, 1, 3]) == 4, 'wrong result'
    assert solution.calculateScore("aba", chars="abc", limits=[1, 2, 5]) == 2, 'wrong result'
    assert solution.calculateScore("leetcode", chars="etc", limits=[2, 1, 2]) == 4, 'wrong result'


if __name__ == '__main__':
    test_calculate_score()
