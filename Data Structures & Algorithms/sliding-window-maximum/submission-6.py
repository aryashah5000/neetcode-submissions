import bisect
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        wndw = deque()
        res = []
        for i, x in enumerate(nums):
            while wndw and nums[wndw[-1]] <= x:
                wndw.pop()
            wndw.append(i)
            if wndw[0] <= i - k:
                wndw.popleft()
            if i >= k - 1:
                res.append(nums[wndw[0]])
        return res