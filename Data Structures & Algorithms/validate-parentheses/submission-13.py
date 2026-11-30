class Solution:
    def isValid(self, s: str) -> bool:
        dicts = {'}': '{', ']': '[', ')': '('}
        stack = []
        for ch in s:
            if ch in dicts.keys():
                if stack and dicts[ch] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(ch)
        if not stack:
            return True
        return False