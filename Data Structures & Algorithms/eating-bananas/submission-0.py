class Solution:

    def findhours(self,ans,piles):
        h=0
        for i in piles:
            h+=int(i/ans)
            if(i%ans!=0):
                h+=1
            
        return h
            



    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        start=1
        end=max(piles)

        ans=0

        while(start<=end):
            mid=start+int((end-start)/2)

            if(self.findhours(mid,piles)==h):
                return mid

            elif (self.findhours(mid,piles)>h):
                start=mid+1
            else:
                end=mid-1

        return start


