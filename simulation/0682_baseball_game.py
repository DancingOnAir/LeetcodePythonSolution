class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stk = []
        for op in operations:
            if op == '+':
                stk.append(stk[-2] + stk[-1])
            elif op == 'D':
                stk.append(stk[-1] * 2)
            elif op == 'C':
                stk.pop()
            else:
                stk.append(int(op))
        return sum(stk)


def test_cal_points():
    assert Solution().calPoints(["5","2","C","D","+"]) == 30, 'wrong result'
    assert Solution().calPoints(["5","-2","4","C","D","9","+","+"]) == 27, 'wrong result'
    assert Solution().calPoints(["1","C"]) == 0, 'wrong result'


if __name__ == '__main__':
    test_cal_points()
