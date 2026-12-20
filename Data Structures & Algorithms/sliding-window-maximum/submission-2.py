class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        for i in range(k - 1):
            heapq.heappush_max(heap, (nums[i], i))
        
        res = []
        for right in range(k - 1, len(nums)):
            heapq.heappush_max(heap, (nums[right], right))
            while not right - k + 1 <= heap[0][1] <= right:
                heapq.heappop_max(heap) 
            res.append(heap[0][0])
        
        return res