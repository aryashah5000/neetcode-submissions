class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) == 0:
            return True
        sFilter = filter(str.isalnum, s.lower())
        s = "".join(sFilter)
        print(s)
        half = -1 * (-len(s) // 2)
        print(len(s))
        print(half)
        if len(s) % 2 == 0:
            i, j = half-1, half
        else:
            i, j = half-1, half-1
        while i >= 0 and j < len(s):
            if s[i] != s[j]:
                return False
            i = i-1
            j = j+1
        return True