class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        res = []
        for i in range(len(nums)):
            k = i + 1
            j = len(nums) - 1
            while k < j:
                if nums[k] + nums[j] == -nums[i]:
                    if (i == 0 or nums[i] != nums[i-1]) and (nums[k] != nums[k-1] or k-1 == i) and (j == len(nums) - 1 or nums[j] != nums[j+1]):
                        res.append([nums[i], nums[k], nums[j]])
                    k = k + 1
                elif nums[k] + nums[j] < -nums[i]:
                    k = k + 1
                else:
                    j = j - 1
        return res