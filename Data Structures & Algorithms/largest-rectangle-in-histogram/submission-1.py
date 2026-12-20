class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []

        leftMost = [-1] * len(heights)
        for i in range(len(heights)):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                leftMost[i] = stack[-1]
            stack.append(i)
        
        stack = []
        rightMost = [len(heights)] * len(heights)
        for i in range(len(heights) - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                rightMost[i] = stack[-1]
            stack.append(i)
        
        res = 0
        for i in range(len(heights)):
            # left boundary = 0 if nothing on the left of the curr bar 
            # is strictly smaller
            leftWidth = leftMost[i] + 1 if leftMost[i] != -1 else 0

            # right boundary = index of last bar if nothing on the right
            # of the curr bar is strictly smaller
            rightWidth = rightMost[i] - 1 if rightMost[i] != len(heights) else len(heights) - 1

            currWidth = rightWidth - leftWidth + 1
            res = max(res, heights[i] * currWidth)
        
        return res