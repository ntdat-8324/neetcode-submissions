class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 1. Brute force
        max = 0
        for i in range(len(prices)-1):
            for j in range(i+1, len(prices)):
                if prices[j] > prices[i] and max < prices[j]-prices[i]:
                    max = prices[j]-prices[i]
        return max

        # 2. Hash
        d = set()
        l = 0
        max_profit = 0

        for r in range(l+1, len(prices)):
            if prices[l] > prices[r]:
                l = r
            else:
                profit = prices[r] - prices[l]

                if profit > max_profit:
                    max_profit = profit
        return max_profit
