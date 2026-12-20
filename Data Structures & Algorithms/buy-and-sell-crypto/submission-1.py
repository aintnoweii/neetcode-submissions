class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxSell = 0
        minBuy = prices[0]
        for p in prices:
            minBuy = min(minBuy, p)
            maxSell = max(maxSell, p - minBuy) 
        return maxSell