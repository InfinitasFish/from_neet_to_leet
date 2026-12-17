from __future__ import annotations


class Solution:
    def rob(self, nums: List[int]) -> int:
        # the idea is to run the previous algorithm twice:
        # for nums[1:] and for nums[:n-1]
        # because if we rob first house, we can't rob last

        if len(nums) == 1:
            return nums[0]

        def rob_sub(nums):
            rob_1 = 0
            rob_2 = 0

            for n in nums:
                temp = max(n + rob_1, rob_2)
                rob_1 = rob_2
                rob_2 = temp

            return rob_2

        return max(rob_sub(nums[:len(nums)-1]), rob_sub(nums[1:]))


s = Solution()
print(s.rob([3,4,3]))  # 4
print(s.rob([2,9,8,3,6]))  # 15
print(s.rob([5,1,2,6,12,7,9,3,4,10]))  # 2+12+9+10=33
print(s.rob([3,7,4,8,1,9,5,2,6,10]))  # 7+8+9+2+10=36
