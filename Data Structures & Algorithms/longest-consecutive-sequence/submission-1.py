class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans=0
        temp=set(nums)
        
        for i in temp:
            if(i-1 in temp):
                continue
            j=i
            tempc=1
            while(j+1 in temp):
                tempc+=1
                j=j+1
            ans=max(ans,tempc)
        
        return ans