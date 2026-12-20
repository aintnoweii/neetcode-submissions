class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixProduct = [0] * len(nums)
        suffixProduct = [0] * len(nums)

        runningPrefixProduct = 1
        runningSuffixProduct = 1
        for i in range(len(nums)):
            runningPrefixProduct *= nums[i]
            prefixProduct[i] = runningPrefixProduct
            runningSuffixProduct *= nums[-(i + 1)]
            suffixProduct[-(i + 1)] = runningSuffixProduct
        
        res = []
        res.append(suffixProduct[1])
        for i in range(1, len(nums) - 1):
            res.append(prefixProduct[i - 1] * suffixProduct[i + 1])
        res.append(prefixProduct[-2])

        return res
