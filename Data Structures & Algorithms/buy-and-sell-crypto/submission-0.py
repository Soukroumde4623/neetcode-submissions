class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        max_profit=0
        profit =0
        for right in range(len(prices)):

            if prices[left]<prices[right]:
                profit = prices[right]- prices[left]

            while prices[left]>prices[right]:
                 left+=1

            max_profit = max(max_profit, profit)   

        return max_profit

        