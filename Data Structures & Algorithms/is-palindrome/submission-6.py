class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) == 0:
            return True
        l, r = 0, len(s) - 1
        s = s.lower()
        while l < r:
            if not s[l].isalnum():
                l = l+1
            elif not s[r].isalnum():
                r = r-1
            else:
                if l < r and s[l] != s[r]:
                    return False
                l = l+1
                r = r-1
        return True