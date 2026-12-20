class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []
        for i in range(len(heights)):
            poppedIdx = i
            while stack and heights[i] < stack[-1][1]:
                poppedIdx, poppedHeight = stack.pop()
                maxArea = max(maxArea, poppedHeight * (i - poppedIdx))
            stack.append((poppedIdx, heights[i]))
            
        while stack:
            poppedIdx, poppedHeight = stack.pop()
            n = len(heights) - 1
            maxArea = max(maxArea, poppedHeight * (n - poppedIdx + 1))
        return maxArea