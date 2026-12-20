class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map = set()
        i, j = 0, 0
        res = 0
        while j < len(s):
            if s[j] in map:
                while s[i] != s[j]:
                    map.remove(s[i])
                    i += 1
                map.remove(s[i])
                i += 1
            map.add(s[j])
            res = max(res, len(map))
            j += 1
        return res