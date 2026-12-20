class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_position = sorted(enumerate(position), key=lambda x:x[1], reverse=True)
        for i in range(len(sorted_position)):
            sorted_position[i] = speed[sorted_position[i][0]] / (target - sorted_position[i][1])

        stack = []
        for sp in sorted_position:
            if stack and sp >= stack[-1]:
                continue
            stack.append(sp)

        return len(stack)