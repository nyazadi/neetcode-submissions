class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0 
        curr = 0 
        ans = 0 

        for right in range(len(prices)): 
            curr = prices[right] - prices[left]
            ans = max(ans, curr)
        
            if prices[right] < prices[left]:
                left=right

        return ans

        