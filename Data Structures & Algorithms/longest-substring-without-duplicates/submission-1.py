class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        j, longest, seen = 0, 0, set()
        for i in range(len(s)):
            while j < i and s[i] in seen:
                seen.remove(s[j])
                j+=1
            seen.add(s[i])
            longest = max(longest, i-j+1)
        return longest