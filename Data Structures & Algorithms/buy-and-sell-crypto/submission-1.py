class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        best_profit = 0 
        while r < len(prices):
            if prices[r] > prices[l]:
                best_profit = max(best_profit, (prices[r] - prices[l]))
            else:
                l = r
            r += 1
        return best_profit