class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return -1 if "HHH" in hamsters or hamsters.startswith("HH") or hamsters.endswith("HH") or hamsters == 'H' else hamsters.count("H") - hamsters.count("H.H")

    def minimumBuckets1(self, hamsters: str) -> int:
        n = len(hamsters)
        last_food = -2
        res = 0
        for i, c in enumerate(hamsters):
            if c == '.':
                continue
            if i - 1 == last_food:
                continue
            if i < n - 1 and hamsters[i + 1] == '.':
                res += 1
                last_food = i + 1
            elif i > 0 and hamsters[i - 1] == '.':
                res += 1
            else:
                return -1
        return res


def test_minimum_buckets():
    solution = Solution()
    assert solution.minimumBuckets("H..H") == 2, 'wrong result'
    assert solution.minimumBuckets(".H.H.") == 1, 'wrong result'
    assert solution.minimumBuckets(".HHH.") == -1, 'wrong result'


if __name__ == '__main__':
    test_minimum_buckets()
