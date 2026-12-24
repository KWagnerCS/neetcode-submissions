class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        l = 0
        for r, sell in enumerate(prices):
            buy = prices[l]
            if sell < buy:
                l = r
            else:
                best = max(best, sell - buy)
        return best


