from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        seen = {}
        for i in range(len(strs)):
            c = ''.join(sorted(strs[i]))
            if c in seen:
                seen[c].append(strs[i])
            else:
                seen[c] = [strs[i]]
        for val in seen.values():
            res.append(val)
        return res