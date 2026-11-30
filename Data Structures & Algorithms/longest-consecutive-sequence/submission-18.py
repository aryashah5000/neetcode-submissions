class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        nums = sorted(set(nums))
        temp, res = 1, 1
        for i in range(0, len(nums) - 1):
            if nums[i] != nums[i+1] - 1:
                temp = 0
            temp += 1
            res = max(temp, res)
        return res