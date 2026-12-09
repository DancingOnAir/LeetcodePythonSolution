class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for w in s.split():
            w1, w2 = w.split('#')
            x = int(w2) % 26
            res.append(''.join(chr((ord(c) - 71 - x) % 26 + 97) for c in w1))
        return ' '.join(res)


def test_decrypt_message():
    solution = Solution()
    assert solution.decryptMessage("abc#1") == "zab", 'wrong result'
    assert solution.decryptMessage("az#2 bcd#27") == "yx abc", 'wrong result'


if __name__ == '__main__':
    test_decrypt_message()
