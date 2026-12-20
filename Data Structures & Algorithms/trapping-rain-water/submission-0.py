class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = [0] * len(height)
        postfix_max = [0] * len(height)

        prefix_max_so_far, postfix_max_so_far = 0, 0
        for i in range(0, len(height)):
            prefix_max[i] = prefix_max_so_far
            prefix_max_so_far = max(prefix_max_so_far, height[i])

            postfix_max[-(i + 1)] = postfix_max_so_far
            postfix_max_so_far = max(postfix_max_so_far, height[-(i + 1)])
        
        res = 0
        for idx, h in enumerate(height):
            surr_height = min(prefix_max[idx], postfix_max[idx])
            if surr_height <= h:
                continue
            res += surr_height - h
        return res