class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        price_min = float("inf")
        profit_max = 0
        
        for price in prices:
            price_min = min(price_min, price)
            profit = price - price_min

            if profit > profit_max:
                profit_max = profit
        
        return profit_max
        