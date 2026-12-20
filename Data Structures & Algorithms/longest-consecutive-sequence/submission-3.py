class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = {}
        res = 0
        for n in nums:
            if n in mp:
                continue
            length = mp.get(n - 1, 0) + 1 + mp.get(n + 1, 0)
            mp[n] = length
            mp[n - mp.get(n - 1, 0)] = length
            mp[n + mp.get(n + 1, 0)] = length
            res = max(res, length)
        return res