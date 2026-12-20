from __future__ import annotations


class Solution_:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # greedy doesn't work
        # un-optimal dfs O(2^n), TLE

        def dfs(amount, count):
            if amount == 0:
                return count
            if amount < 0:
                return -1

            min_count = float("inf")
            for c in coins:
                temp = dfs(amount - c, count + 1)
                if temp != -1:
                    min_count = min(temp, min_count)

            return min_count

        min_count = dfs(amount, 0)
        return min_count if min_count != float("inf") else -1


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # right-to-left dp approach
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for c in coins:
                if i - c >= 0:
                    dp[i] = min(dp[i], 1 + dp[i - c])

        return dp[amount] if dp[amount] != float("inf") else -1


s = Solution()
print(s.coinChange([1,3,5], 12))  # 4
print(s.coinChange([1,5,10], 12))  # 3
print(s.coinChange([2], 3))  # -1
print(s.coinChange([1], 0))  # 0
print(s.coinChange([1,3,4], 6))  # 2

