class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        for r in range(len(nums) - 1):
            i, j = r + 1, len(nums) - 1
            while i < j:
                if nums[i] + nums[j] + nums[r] == 0:
                    res.add((nums[r], nums[i], nums[j]))
                    i+=1
                    j-=1
                elif nums[i] + nums[j] + nums[r] < 0:
                    i+=1
                else:
                    j-=1
        return list(res)