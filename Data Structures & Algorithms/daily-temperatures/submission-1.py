class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack, res = [], [0] * len(temperatures)
        for i, x in enumerate(temperatures):
            while stack and x > temperatures[stack[-1]]:
                length = stack.pop()
                res[length] = i - length
            stack.append(i)
        return res