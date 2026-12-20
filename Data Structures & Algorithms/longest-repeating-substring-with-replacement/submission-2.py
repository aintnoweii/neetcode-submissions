
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right, res = 0, 0, 0
        seen = [0] * 26
        while right < len(s):
            seen[ord(s[right]) - ord('A')] += 1
            while (right - left + 1) - max(seen) > k:
                seen[ord(s[left]) - ord('A')] -= 1
                left += 1
            res = max(res, right - left + 1)
            right += 1
        return res
