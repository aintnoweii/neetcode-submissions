class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        signs = ["+", "-", "*", "/"]
        stack = []
        for t in tokens:
            if t in signs:
                operand_2 = stack.pop()
                operand_1 = stack.pop()
                if t == "+":
                    stack.append(operand_1 + operand_2)
                elif t == "-":
                    stack.append(operand_1 - operand_2)
                elif t == "*":
                    stack.append(operand_1 * operand_2)
                elif t == "/":
                    stack.append(int(operand_1 / operand_2))
            else:
                stack.append(int(t))
        return stack[0]