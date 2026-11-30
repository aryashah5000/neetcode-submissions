class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            k = i + 1
            j = len(nums) - 1
            while k < j:
                if nums[k] + nums[j] == -nums[i]:
                    if [nums[i], nums[k], nums[j]] not in res:
                        res.append([nums[i], nums[k], nums[j]])
                    k = k + 1
                elif nums[k] + nums[j] < -nums[i]:
                    k = k + 1
                else:
                    j = j - 1
        return res