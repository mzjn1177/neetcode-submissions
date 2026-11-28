class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        low =  float('inf')
        for x in prices:
            low = min(x, low)
            profit = max(x-low, profit)

        return profit