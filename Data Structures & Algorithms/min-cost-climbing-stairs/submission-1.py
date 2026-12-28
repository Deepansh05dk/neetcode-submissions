class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        ans=10001

        temp=[10001 for i in range(0,len(cost))]
        temp[0]=0
        temp[1]=0

        for i in range(0,len(cost)):
            if(temp[i]==10001):
                continue

            value=temp[i]+cost[i]
            
            if(i+1<len(cost)):
                temp[i+1]=min(temp[i+1],value)

            else:
                ans=min(ans,value)

            if(i+2<len(cost)):
                temp[i+2]=min(temp[i+2],value)

            else:
                ans=min(ans,value)

        return ans
            


        