from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for i in range(len(strs)):
            c = ''.join(sorted(strs[i]))
            seen[c].append(strs[i])
        return list(seen.values())