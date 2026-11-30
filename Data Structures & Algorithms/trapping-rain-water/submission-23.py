class Solution:
    def trap(self, height: List[int]) -> int:
        j, k, area = 0, 0, 0
        bound = 0
        while k < len(height):
            bound = k
            j = k + 1
            if height[k] > 0:
                count = 0
                while j < len(height) and height[j] < height[k]:
                    count += height[j]
                    j+=1
                if j < len(height):
                    area += min(height[k], height[j]) * (j-k-1) - count
            k = j

        k = len(height) - 1
        while k > bound:
            j = k - 1
            if height[k] > 0:
                count = 0
                while j >= bound and height[j] < height[k]:
                    count += height[j]
                    j-=1
                if j >= bound:
                    area += min(height[k], height[j]) * (k-j-1) - count
            k = j
        return area