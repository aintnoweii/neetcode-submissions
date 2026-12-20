class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixProduct = [0] * len(nums)
        suffixProduct = [0] * len(nums)

        prefixProduct[0] = 1
        suffixProduct[-1] = 1
        for i in range(1, len(nums)):
            prefixProduct[i] = prefixProduct[i - 1] * nums[i - 1]
            suffixProduct[-(i + 1)] = suffixProduct[-i] * nums[-i]
        
        res = [0] * len(nums)
        for i in range(len(nums)):
            res[i] = prefixProduct[i] * suffixProduct[i]
        return res
