class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charSet, res = set(s), 0
        for c in charSet:
            l, count, replace = 0, 0, 0
            for r in range(len(s)):
                if s[r] == c:
                    count += 1
                elif replace < k:
                    replace += 1
                    count += 1
                else:
                    count += 1
                    while l < r and s[l] == c:
                        count -= 1
                        l += 1
                    if l < r:
                        count -= 1
                        l += 1
                    else:
                        count = 0
                res = max(res, count)
        return res