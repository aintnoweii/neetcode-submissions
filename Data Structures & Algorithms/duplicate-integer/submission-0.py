class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}
        for elem in nums:
            if elem not in map:
                map[elem] = 1
                continue
            return True
        return False