class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = res = 0
        seen = [0] * 26
        for right in range(len(s)):
            seen[ord(s[right]) - ord('A')] += 1
            while right - left + 1  - max(seen) > k:
                seen[ord(s[left]) - ord('A')] -= 1
                left += 1
            res = max(res, right - left + 1)
        return res 