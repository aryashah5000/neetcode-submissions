class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        maxm, count = 1, 1
        seen = set()
        if len(nums) < 1:
            return 0
        for i in range(len(nums)-1):
            if nums[i+1] not in seen:
                if nums[i] + 1 == nums[i+1]:
                    count = count + 1
                else:
                    if count > maxm:
                        maxm = count
                    count = 1
            seen.add(nums[i+1])
        if count > maxm:
            maxm = count
        return maxm
            

