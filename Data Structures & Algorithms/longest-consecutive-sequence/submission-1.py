class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        for n in nums:
            seen.add(n)
        
        highest_count = 0
        while seen:
            original_extracted_elem = seen.pop()
            running_count = 1

            extracted_elem = original_extracted_elem
            while extracted_elem + 1 in seen:
                seen.remove(extracted_elem + 1)
                extracted_elem += 1
                running_count += 1
                
            extracted_elem = original_extracted_elem
            while extracted_elem - 1 in seen:
                seen.remove(extracted_elem - 1)
                extracted_elem -= 1
                running_count += 1
            
            highest_count = max(highest_count, running_count)
        return highest_count
        