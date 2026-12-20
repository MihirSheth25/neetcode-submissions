class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP, i, j = 0, 0, 1

        while j < len(prices):
            if prices[j] < prices[i]:
                i = j
            prof = prices[j] - prices[i]
            maxP = max(maxP, prof)
            j += 1
        return maxP
