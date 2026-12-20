class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_position = sorted(enumerate(position), key=lambda x:x[1], reverse=True)
        expected_timing = []
        for i in range(len(sorted_position)):
            expected_timing.append(speed[sorted_position[i][0]] / (target - sorted_position[i][1]))

        stack = []
        for et in expected_timing:
            if stack and et >= stack[-1]:
                continue
            stack.append(et)

        return len(stack)