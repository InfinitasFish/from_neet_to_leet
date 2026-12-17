from __future__ import annotations


class Solution:
    def longestPalindrome(self, s: str) -> str:
        # expand to left and right from particular idx
        # we can either start from single char (odd length)
        # or from a pair of characters (even length)

        n = len(s)
        max_len = 1
        res = s[0]
        # odd palindromes
        for i in range(n):
            l = i - 1
            r = i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > max_len:
                    max_len = r - l + 1
                    res = s[l:r+1]
                l -= 1
                r += 1

        # even palindromes
        for i in range(1, n):
            l = i - 1
            r = i
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > max_len:
                    max_len = r - l + 1
                    res = s[l:r + 1]
                l -= 1
                r += 1

        return res


class Solution_:
    def longestPalindrome(self, s: str) -> str:
        # more 'clean' solution
        # well actually not cleaner than mine
        res = ""
        max_len = 0

        for i in range(len(s)):
            # odd length
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > max_len:
                    res = s[l:r+1]
                    max_len = r - l + 1

                l -= 1
                r += 1

            # even length
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > max_len:
                    res = s[l:r+1]
                    max_len = r - l + 1

                l -= 1
                r += 1


        return res


s = Solution()
print(s.longestPalindrome("ababd"))  # bab
print(s.longestPalindrome("abbc"))  # bb
