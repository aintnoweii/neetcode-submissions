class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        signs = ["+", "-", "*", "/"]
        stack = []
        for t in tokens:
            if t in signs:
                operand_2 = int(stack.pop())
                operand_1 = int(stack.pop())
                if t == "+":
                    stack.append(operand_1 + operand_2)
                elif t == "-":
                    stack.append(operand_1 - operand_2)
                elif t == "*":
                    stack.append(operand_1 * operand_2)
                elif t == "/":
                    stack.append(operand_1 / operand_2)
            else:
                stack.append(t)
        return int(stack[0])