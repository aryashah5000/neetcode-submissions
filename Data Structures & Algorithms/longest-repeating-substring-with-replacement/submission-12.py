class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        characters, longest = set(s), 0
        for c in characters:
            i , count, replace = 0, 0, 0
            for j in range(len(s)):
                if s[j] == c:
                    count += 1
                elif replace < k:
                    replace += 1
                    count += 1
                else:
                    count += 1
                    while s[i] == c and i < j:
                        count -= 1
                        i += 1
                    if i < j:
                        count -= 1
                        i += 1
                    else:
                        count = 0
                longest = max(longest, count)
        return longest