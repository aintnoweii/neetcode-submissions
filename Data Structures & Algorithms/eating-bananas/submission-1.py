class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        res = 0
        while left <= right:
            middle = left + (right - left) // 2
            hoursNeeded = 0
            for i in range(len(piles)):
                # without import: -(-piles[i] // midd)
                # hoursNeeded += math.ceil(piles[i] / middle)
                hoursNeeded += -(-piles[i] // middle)
            
            if hoursNeeded <= h:
                right = middle - 1
                res = middle
            else:
                left = middle + 1
        return res