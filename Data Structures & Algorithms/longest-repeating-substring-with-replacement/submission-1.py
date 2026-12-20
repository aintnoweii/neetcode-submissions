class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right = 0, 0
        seen = [0] * 26
        res = 0
        while right < len(s):
            substring_len = right - left + 1
            seen[ord(s[right]) - ord('A')] += 1
            if substring_len - max(seen) <= k:
                res = max(res, substring_len)
                right += 1
                continue
            seen[ord(s[left]) - ord('A')] -= 1
            seen[ord(s[right]) - ord('A')] -= 1
            left += 1
        return res