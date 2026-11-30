from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        topk = list(Counter(nums).items())
        topk.sort(key=lambda x: x[1])
        topk.reverse()
        for tup in topk:
            k-=1
            res.append(tup[0])
            if k == 0:
                return res