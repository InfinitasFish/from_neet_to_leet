from __future__ import annotations


class Solution__:
    def rob(self, nums: List[int]) -> int:
        # educational, because why not

        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        def step(idx):
            if idx >= len(nums):
                return 0

            max_ = 0
            for i in range(idx + 2, len(nums)):
                max_ = max(max_, step(i))

            return nums[idx] + max_

        return max(step(0), step(1))


class Solution_:
    def rob(self, nums: List[int]) -> int:
        # can not rob two adjacent houses
        # bottom-up dp, maximize "cost"

        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        for i in range(len(nums) - 3, -1, -1):
            nums[i] += max(nums[i + 2:])

        return max(nums[0], nums[1])


class Solution:
    def rob(self, nums: List[int]) -> int:
        # more optimized solution with only two variables
        # keep max instead of doing max(nums[i + 2:]) on each step
        rob_1 = 0
        rob_2 = 0

        # [rob_1, rob_2, n, n+1, ...]
        for n in nums:
            temp = max(n + rob_1, rob_2)
            rob_1 = rob_2
            rob_2 = temp

        return rob_2


s = Solution()
print(s.rob([1,1,3,3]))  # 4
print(s.rob([2,9,8,3,6]))  # 16
print(s.rob([2,1,1,2]))  # 4
