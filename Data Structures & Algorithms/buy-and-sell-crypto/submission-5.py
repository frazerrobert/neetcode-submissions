class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buying_price = float('inf')

        for price in prices:
            if price < buying_price:
                buying_price = price
            else:
                max_profit = max(max_profit, price - buying_price)

        return max_profit

        # T: O(N)
        # S: O(1)