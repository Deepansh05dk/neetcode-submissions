class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        rightmax=[i for i in prices]
        maximum=0
        for i in range(len(rightmax)-1,-1,-1):
            maximum=max(maximum,rightmax[i])
            rightmax[i]=maximum

        ans=0
        for i in range(0,len(prices)):
            ans=max(ans,rightmax[i]-prices[i])

        return ans