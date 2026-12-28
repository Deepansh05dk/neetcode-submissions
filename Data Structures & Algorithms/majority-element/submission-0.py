class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        elem=None
        count=0

        for i in nums:
            if(elem==None):
                count=1
                elem=i
                continue

            if(elem==i):
                count+=1

            else:
                count-=1
                if(count==0):
                    elem=None

        return elem
        