from __future__ import annotations


class Solution_:
    def maxProduct(self, nums: List[int]) -> int:
        # brute-force, O(n^2)
        max_prod = -float("inf")
        for i in range(len(nums)):
            run_prod = 1
            for j in range(i, len(nums)):
                run_prod *= nums[j]
                if run_prod > max_prod:
                    max_prod = run_prod

        return max_prod


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # keep max and min product of each subarray

        max_run = 1
        min_run = 1
        res = max(nums)

        for n in nums:
            if n == 0:
                max_run = 1
                min_run = 1

            temp = max_run * n
            # our choices: multiply either of run by n, or just n
            # we can't compare to either of run by itself because
            # we'd break subarray logic, and it would be global max/min
            max_run = max(max_run * n, n * min_run, n)
            min_run = min(temp, n * min_run, n)
            res = max(res, max_run)

        return res



s = Solution()
# print(s.maxProduct([2,4,-3,5]))  # 8
# print(s.maxProduct([-3, 0, -2]))  # 0
# print(s.maxProduct([2,-4,-3,-5]))  # 24
# print(s.maxProduct([-3,0,1,-2]))  # 1
# print(s.maxProduct([-2, 3, -4]))  # 24
print(s.maxProduct([10, -2, 3, -4]))  # 240
