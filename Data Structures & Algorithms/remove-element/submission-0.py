class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k=0
        start=0
        
        while(k<len(nums)):
            if(nums[k]!=val):
                nums[start]=nums[k]
                start+=1
            
            k+=1

        return start



        