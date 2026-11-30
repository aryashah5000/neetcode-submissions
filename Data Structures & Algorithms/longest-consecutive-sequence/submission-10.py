class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        maxm, count, i = 1, 1, 0
        sNums = set(nums)
        if len(sNums) < 1:
            return 0
        while i < len(nums):
            temp = i
            while nums[i] + 1 in sNums:
                count = count + 1
                i = nums.index(nums[i]+1)
            i = temp + 1 
            maxm = max(maxm, count)
            count = 1
        return maxm
            

