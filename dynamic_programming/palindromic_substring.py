from  __future__ import annotations


class Solution:
    def countSubstrings(self, s: str) -> int:
        # hmm
        # we can find palindromes longer than one char
        # by expanding to left and right
        res = len(s)
        n = len(s)
        for i in range(n):
            # odd
            l, r = i - 1, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

            # even
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

        return res



s = Solution()
print(s.countSubstrings("abc"))  # 3
print(s.countSubstrings("aaa"))  # 6

