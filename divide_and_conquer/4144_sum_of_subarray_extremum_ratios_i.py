class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        def helper(l: int, r: int) -> float:
            if l == r:
                return 1.0

            mid = (l + r) // 2
            res = helper(l, mid) + helper(mid + 1, r)

            size = r - mid
            r_max = [0] * (size + 1)
            r_min = [0] * (size + 1)
            sum_max = [0] * (size + 1)
            sum_min = [0] * (size + 1)
            sum_max_min = [0] * (size + 1)
            mx, mn = 0, float('inf')
            for i in range(1, size + 1):
                x = nums[mid + i]
                mx = max(mx, x)
                mn = min(mn, x)
                r_max[i] = mx
                r_min[i] = mn
                sum_max[i] = sum_max[i - 1] + mx
                sum_min[i] = sum_min[i - 1] + 1 / mn
                sum_max_min[i] = sum_max_min[i - 1] + mx / mn

            p, q = 0, 0
            mx, mn = 0, float('inf')
            for i in range(mid, l - 1, -1):
                mx = max(mx, nums[i])
                while p < size and r_max[p + 1] <= mx:
                    p += 1

                mn = min(mn, nums[i])
                while q < size and r_min[q + 1] >= mn:
                    q += 1

                # 最大值和最小值都来自左半边
                res += min(p, q) * mx / mn
                if p < q:
                    # 最大值来自右半边, 最小值来自左半边
                    res += (sum_max[q] - sum_max[p]) / mn
                elif q < p:
                    # 最大值来自左半边, 最小值来自右半边
                    res += mx * (sum_min[p] - sum_min[q])
                # 最大值和最小值都来自右半边
                res += sum_max_min[size] - sum_max_min[max(p, q)]
            return res

        return helper(0, len(nums) - 1)


def test_extremum_ratios_sum():
    solution = Solution()
    assert abs(solution.extremumRatioSum([1, 3, 2]) - 10.50000) < 1e-5, 'wrong result'
    assert abs(solution.extremumRatioSum([3,7]) - 4.33333) < 1e-5, 'wrong result'
    assert abs(solution.extremumRatioSum([6,6,6,6,6]) - 15.00000) < 1e-5, 'wrong result'


if __name__ == '__main__':
    test_extremum_ratios_sum()
