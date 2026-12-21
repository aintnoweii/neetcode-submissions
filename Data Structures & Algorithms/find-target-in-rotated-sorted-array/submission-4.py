class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # find the pivot first
        left = 0
        right = len(nums) - 1
        while left < right:
            middle = left + (right - left) // 2
            if nums[middle] > nums[right]:
                left = middle + 1
            else:
                right = middle
        minimum = left 


        if nums[minimum] <= target <= nums[-1]:
            left = minimum
            right = len(nums) - 1
        elif minimum > 0 and nums[0] <= target <= nums[minimum - 1]:
            left = 0
            right = minimum - 1
        else:
            return -1

        while left <= right:
            middle = left + (right - left) // 2
            if nums[middle] == target:
                return middle
            elif nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1

        return -1 