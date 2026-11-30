class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen, longest, i = set(), 0, 0
        for j in range(len(s)):
            while s[j] in seen and i < j:
                seen.remove(s[i])
                i += 1
            seen.add(s[j])
            longest = max(longest, j-i+1)
        return longest