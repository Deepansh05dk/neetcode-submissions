class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minl=prices[0]
        ans=0

        for i in range(1,len(prices)):
            if(prices[i]<minl):
                minl=prices[i]
                continue
            ans=max(ans,prices[i]-minl)
        
        return ans
                
