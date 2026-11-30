class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights) - 1
        maxArea = 0
        while i < j:
            if heights[i] < heights[j]:
                maxArea = max(maxArea, heights[i] * (j-i))
                i = i + 1
            else:
                maxArea = max(maxArea, heights[j] * (j-i))
                j = j - 1
        return maxArea;

