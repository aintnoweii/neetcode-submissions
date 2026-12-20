class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        if len(prices) == 1:
            return res
        
        left = 0
        right = 1

        while right < len(prices):
            if prices[right] < prices[left]:
                left = right
                right += 1
                continue
            diff = prices[right] - prices[left]
            res = max(res, diff)
            right += 1
        return res