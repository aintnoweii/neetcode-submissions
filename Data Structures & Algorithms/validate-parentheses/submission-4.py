class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == '(' or c == '{' or c == '[':
                stack.append(c)
            else:
                if not stack:
                    stack.append(c)
                    continue
                top = stack[-1]
                if (top == '(' and c == ')') or (top == '{' and c == '}') or (top == '[' and c == ']'):
                    stack.pop()
                else:
                    return False
        return False if stack else True