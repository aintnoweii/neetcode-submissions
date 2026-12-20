class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = [0] * len(height)
        postfix_max = [0] * len(height)

        for i in range(1, len(height)):
            prefix_max[i] = max(prefix_max[i - 1], height[i - 1])
            postfix_max[-(i + 1)] = max(postfix_max[-i], height[-i])

        res = 0
        for idx, h in enumerate(height):
            res += max(0, min(prefix_max[idx], postfix_max[idx])- h)
        return res