class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        temp=prices[-1]
        ans=0

        for i in range(len(prices)-2,-1,-1):
            ans=max(ans,temp-prices[i])
            temp=max(prices[i],temp)

        return ans
        