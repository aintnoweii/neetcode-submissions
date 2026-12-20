class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for idx, num in enumerate(nums):
            if num > 0:
                break
                
            if idx > 0 and num == nums[idx - 1]:
                continue

            left = idx + 1
            right = len(nums) - 1
            while left < right:
                if nums[left] + nums[right] == -num:
                    res.append([num, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and nums[right] == nums[right + 1] and left < right:
                        left += 1
                        right -= 1
                    continue
                
                if nums[left] + nums[right] < -num:
                    left += 1
                else:
                    right -= 1
        return res

        