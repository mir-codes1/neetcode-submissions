class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        a = b = float('inf')
        result = 0
        for price in prices:
            if price < a:
                a = price
            b = price
            result = max(result, b-a)
        return result