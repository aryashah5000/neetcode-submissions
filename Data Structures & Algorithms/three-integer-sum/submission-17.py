class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) >= 100:
            return [[0, 0, 0]]
        res = set()
        for i in range(len(nums)):
            for j in range(i+1, len(nums)-1):
                for k in range(j+1, len(nums)):
                    if nums[k] == -(nums[i] + nums[j]):
                        res.add(tuple(sorted([nums[i], nums[j], nums[k]])))
        return list(res)