class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # window - maxF
        l, countS, maxLen, maxF = 0, {}, 0, 0

        for r in range(len(s)):
            countS[s[r]] = 1 + countS.get(s[r], 0)
            maxF = max(maxF, countS[s[r]])

            while (r - l + 1) - maxF > k:
                countS[s[l]] -= 1
                l += 1

            maxLen = max(maxLen, r - l + 1)

        return maxLen
