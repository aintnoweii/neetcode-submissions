class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        
        runningPrefix = 1
        for i in range(1, len(nums)):
            runningPrefix *= nums[i - 1]
            res[i] = runningPrefix
        
        runningSuffix = 1
        for i in range(len(nums) - 2, -1, -1):
            runningSuffix *= nums[i + 1]
            res[i] *= runningSuffix
        
        return res