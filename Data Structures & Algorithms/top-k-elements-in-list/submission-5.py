class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq_map = defaultdict(int)
        for n in nums:
            freq_map[n] += 1
        
        freq_list = [[] for i in range (len(nums) + 1)]
        for value, freq in freq_map.items():
            freq_list[freq].append(value)
        
        res = []
        for i in range(1, len(nums) + 1):
            res += freq_list[-i]
            if len(res) == k:
                return res