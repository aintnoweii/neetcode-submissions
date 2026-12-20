class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = list(zip(position, speed))
        pair.sort(reverse=True)
        stack = []
        for p, s in pair:
            ideal_timing = (target - p) / s
            if stack and ideal_timing <= stack[-1]:
                continue
            stack.append(ideal_timing)
        return len(stack)