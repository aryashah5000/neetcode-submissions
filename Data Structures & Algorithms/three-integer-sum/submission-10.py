class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            k = i + 1
            j = len(nums) - 1
            if i == 0 or nums[i-1] != nums[i]:
                while k < j:
                    if nums[k] + nums[j] == -nums[i]:
                        res.append([nums[i], nums[k], nums[j]])
                        k = k + 1
                        while k < j and nums[k] == nums[k-1]:
                            k = k + 1
                        j = j - 1
                    elif nums[k] + nums[j] < -nums[i]:
                        k = k + 1
                    else:
                        j = j - 1
        return res