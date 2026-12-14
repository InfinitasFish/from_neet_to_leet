from __future__ import annotations


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]

        # go to the base case first
        perms = self.permute(nums[1:])
        res = []
        # for each permutation
        for p in perms:
            # in each possible place
            for i in range(len(p) + 1):
                p_copy = p.copy()
                # add first element while backtracking
                p_copy.insert(i, nums[0])
                res.append(p_copy)

        return res


s = Solution()
print(s.permute([1,2,3]))  # [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
print(s.permute([7]))  # [[7]]
