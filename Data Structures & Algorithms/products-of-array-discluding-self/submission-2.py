class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if not nums:
            return []
        zeros, product, res = 0, 0, []
        for num in nums:
            if num == 0:
                zeros+=1
        if zeros != 1:
            product = nums[0]
            for i in range(1, len(nums)):
                product *= nums[i]
            for num in nums:
                if num == 0:
                    res.append(product)
                else:
                    res.append(int(product / num))
        else:
            product = 1
            for i in range(len(nums)):
                if nums[i] != 0:
                    product *= nums[i]
            for num in nums:
                if num == 0:
                    res.append(product)
                else:
                    res.append(0)
        return res
