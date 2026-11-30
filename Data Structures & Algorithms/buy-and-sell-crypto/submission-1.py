class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit, buy = 0, 0
        for sell in range(len(prices)):
            while prices[sell] < prices[buy] and buy < sell:
                buy += 1
            profit = max(profit, prices[sell] - prices[buy])
        return profit
