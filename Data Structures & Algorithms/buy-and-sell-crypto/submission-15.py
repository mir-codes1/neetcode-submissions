class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # approach:
        #   static left pointer and right incrementing pointer
        #   if right pointer is ever lower than left pointer then shift left
        highest = profit = 0
        left = right = 0

        for right in range(len(prices)):
            if prices[right] < prices[left]:
                highest = max(highest, profit)
                left = right
            profit = max(profit, prices[right]-prices[left])
        return max(highest, profit)