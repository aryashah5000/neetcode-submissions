import bisect
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        if len(nums) < k:
            return [max(nums)]
        wndw = deque(i for i in range(k-1))
        wndwNum = sorted(nums[:k-1])
        maxs = []
        for i in range(k-1, len(nums)):
            bisect.insort(wndwNum, nums[i])
            wndw.append(i)
            maxs.append(wndwNum[-1])
            out = nums[i - k + 1]
            del wndwNum[bisect.bisect_left(wndwNum, out)]
        return maxs