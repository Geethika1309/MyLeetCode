class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        profit = 0
        
        for price in prices:
            if price < min_price:
                min_price = price          # Found a cheaper day to buy
            elif price - min_price > profit:
                profit = price - min_price # Found a better profit
                
        return profit