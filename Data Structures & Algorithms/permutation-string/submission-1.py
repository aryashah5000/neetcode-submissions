class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        li, i = list(s1), 0
        temp = li[:]
        for j in range(len(s2)):
            if s2[j] in temp:
                temp.remove(s2[j])
            elif s2[j] in li:
                while i < j and s2[j] not in temp:
                    temp.append(s2[i])
                    i += 1
                temp.remove(s2[j])
            else:
                temp = li[:]
                i = j
            if not temp:
                return True
        return False