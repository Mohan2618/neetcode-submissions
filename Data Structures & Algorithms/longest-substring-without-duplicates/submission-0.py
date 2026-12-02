class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = {}
        mx_len = 0

        l = 0
        for r in range(len(s)):
            if s[r] not in d:
                d[s[r]] = 1
            else:
                d[s[r]] += 1

            while d[s[r]] > 1:
                d[s[l]] -= 1

                if d[s[l]] == 0:
                    del d[s[l]]
                l += 1
            mx_len = max(mx_len, r - l + 1)

        return mx_len
