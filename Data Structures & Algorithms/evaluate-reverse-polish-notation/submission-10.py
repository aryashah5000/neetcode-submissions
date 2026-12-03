class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if ch == '*':
                first = stack.pop()
                second = stack.pop()
                stack.append(first * second)
            elif ch == '/':
                second = stack.pop()
                first = stack.pop()
                if abs(second) > abs(first):
                    stack.append(0)
                else:
                    res = first / second
                    if abs(res) > res:
                        stack.append(-(first // -second))
                    else:
                        stack.append(first // second)
            elif ch == '+':
                first = stack.pop()
                second = stack.pop()
                stack.append(first + second)
            elif ch == '-':
                second = stack.pop()
                first = stack.pop()
                stack.append(first - second)
            else:
                stack.append(int(ch))
        return stack[-1]