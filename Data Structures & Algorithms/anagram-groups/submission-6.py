class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        dbl = []
        for i, n in enumerate(strs):
            nStr = "".join(sorted(n))
            if (nStr in seen):
                seen[nStr].append(n)
            else:
                seen[nStr] = [n]

        dbl=[x for x in seen.values()]
        return dbl