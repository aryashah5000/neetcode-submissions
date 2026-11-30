class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if not nums:
            return []
        pref, suf, res = [1], [0] * len(nums), []
        suf[len(nums) - 1] = 1
        prod = 1
        for i in range(1, len(nums)):
            prod *= nums[i-1]
            pref.append(prod)
        prod = 1
        for i in range(len(nums) - 2, -1, -1):
            prod *= nums[i+1]
            suf[i] = prod
        for i in range(len(nums)):
            res.append(pref[i]*suf[i])
        return res