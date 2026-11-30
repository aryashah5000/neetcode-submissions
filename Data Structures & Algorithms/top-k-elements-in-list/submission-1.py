from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cNums = sorted(Counter(nums).items(), key=lambda item: item[1])
        print(cNums)
        l = []
        for i, n in enumerate(cNums):
            if (i > len(cNums) - k-1):
                l.append(n[0])
        return l
