class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        j, profit = 0, 0
        for i in range(len(prices)):
            while j < i and prices[i] < prices[j]:
                j+=1
            profit = max(profit, prices[i]-prices[j])
        return profit
    