from __future__ import annotations


class Solution__:
    def numDecodings(self, s: str) -> int:
        # simple left-to-right dfs, O(2^n), TLE

        res = 0
        def dfs(i, str):
            if i >= len(str):
                nonlocal res
                res += 1
                return

            # one char step
            if int(str[i]) != 0:
                dfs(i + 1, str)

            # two chars step
            if i < len(str) - 1:
                # if first char is "1", we can choose any next char
                # if first char is "2", we have upper bound "6"
                if int(str[i]) == 1:
                    dfs(i + 2, str)
                elif int(str[i]) == 2 and int(s[i + 1]) <= 6:
                    dfs(i + 2, str)

        dfs(0, s)
        return res


class Solution_:
    def numDecodings(self, s: str) -> int:
        # same idea with dp cache to not repeat the same steps
        dp = {len(s): 1}

        def dfs(i):
            if i in dp:
                return dp[i]
            if s[i] == "0":
                return 0

            res = dfs(i + 1)
            if (i + 1 < len(s) and
                (s[i] == "1" or s[i] == "2" and int(s[i + 1]) <= 6)):
                res += dfs(i + 2)

            dp[i] = res
            return res

        return dfs(0)


class Solution:
    def numDecodings(self, s: str) -> int:
        # optimized by space solution, O(1) space
        pass


s = Solution_()
# print(s.numDecodings("12"))  # 2
# print(s.numDecodings("123456"))  # 3
# print(s.numDecodings("226"))  # 3
# print(s.numDecodings("2101"))  # 1
# print(s.numDecodings("01"))  # 0
# print(s.numDecodings("605")) # 0
# print(s.numDecodings("1123"))  # 5
print(s.numDecodings("2511055971756562"))  # 4
