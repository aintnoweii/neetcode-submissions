class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = defaultdict(int)
        for n in nums:
            freq_map[n] += 1
        
        freq_list = [None] * (len(nums) + 1)
        for value, freq in freq_map.items():
            if freq_list[freq] is not None:
                freq_list[freq].append(value)
            else:
                freq_list[freq] = [value]
        
        res = []
        for i in range(1, len(nums) + 1):
            if freq_list[-i] is not None:
                res += freq_list[-i]
                if len(res) == k:
                    return res