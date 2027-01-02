class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minl=prices[0]
        ans=0

        for i in range(1,len(prices)):
            ans=max(ans,max(0,prices[i]-minl))
            minl=min(minl,prices[i])
        
        return ans
                
