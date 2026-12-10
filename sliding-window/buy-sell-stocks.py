class Solution:
    def maxProfit(self, stocks):
        if not stocks:
            return 0

        cheapest = stocks[0]
        max_profit = 0

        for price in stocks:
            if price - cheapest > max_profit:
                max_profit = price - cheapest
            elif price < cheapest:
                cheapest = price

        return max_profit

    

sol = Solution()
stocks = [7, 2, 10, 1, 5, 6]
print(sol.maxProfit(stocks))  