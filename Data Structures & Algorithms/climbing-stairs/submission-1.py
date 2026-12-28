class Solution:
    def climbStairs(self, n: int) -> int:
        
        a=[0 for i in range(0,n+1)]
        a[0]=1

        for i in range(0,len(a)):
            if(i+1<len(a)):
                a[i+1]+=a[i]
            if(i+2<len(a)):
                a[i+2]+=a[i]

        return a[n]



        