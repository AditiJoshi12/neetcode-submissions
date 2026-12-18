class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        rest, hold, sold = 0, -prices[0], 0

        for price in prices[1:]:
            prev_hold, prev_rest, prev_sold = hold, rest, sold

            hold = max(prev_hold, prev_rest - price)
            sold = prev_hold + price
            rest = max(prev_rest, prev_sold)

        return max(rest, sold)