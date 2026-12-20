class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_area_seen = min(heights[left], heights[right]) * (right - left)
        while left < right:
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
            max_area_seen = max(max_area_seen, min(heights[left], heights[right]) * (right - left))
        return max_area_seen