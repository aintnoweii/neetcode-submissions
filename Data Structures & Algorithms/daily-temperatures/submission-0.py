class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                popped_idx = stack.pop()
                result[popped_idx] = i - popped_idx 
            stack.append(i)
        return result