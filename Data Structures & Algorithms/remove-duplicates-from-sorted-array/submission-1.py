class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        temp,k,start=1,1,1
      

        while(start<len(nums)):
            if(nums[start-1]!=nums[start]):
                k+=1
                nums[temp]=nums[start]
                temp+=1
    
            start+=1
            
        return k