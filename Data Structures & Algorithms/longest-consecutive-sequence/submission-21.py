class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        if len(nums) <= 1:
            return len(nums)
        temp, res = 1, 0
        for i in range(len(nums) - 1):
            if nums[i] != nums[i+1] - 1:
                temp = 0
            temp += 1
            res = max(temp, res)
        return res