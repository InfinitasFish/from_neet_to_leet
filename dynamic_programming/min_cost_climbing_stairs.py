from __future__ import annotations


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # pay the cost, move +1 or +2, costs are non-negative
        # standard bottom-up approach

        for i in range(len(cost) - 3, -1, -1):
            cost[i] = min(cost[i] + cost[i + 1], cost[i] + cost[i + 2])

        return min(cost[0], cost[1])


s = Solution()
print(s.minCostClimbingStairs([1,2,3]))  # 2
print(s.minCostClimbingStairs([1,2,1,2,1,1,1]))  # 4

