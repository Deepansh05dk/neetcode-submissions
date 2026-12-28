class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if(len(nums)==0):
            return 0
        ans=1
        a={}
        for i in nums:
            a[i]=True

        for i in nums:
            curr=1
            temp=i

            if(temp-1 in a):
                continue

            while(temp+1 in a):
                curr+=1
                temp+=1
                ans=max(ans,curr)

        return ans

            


        


        