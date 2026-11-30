from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""
        need = Counter(t)
        missing = len(t)
        start, length = 0, float("inf")
        i = 0
        for j, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[i]] < 0:
                    need[s[i]] += 1
                    i += 1
                if j - i + 1 < length:
                    start, length = i, j - i + 1
                need[s[i]] += 1
                missing += 1
                i += 1
        return s[start: start + length] if length != float("inf") else ""