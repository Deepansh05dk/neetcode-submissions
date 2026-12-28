class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a={}
        ans=[]

        for i in range(0,len(nums)):
            curr=nums[i]
            if(curr in a):
                a[curr].append(i)
            else:
                a[curr]=[i]


        for i in nums:
            if(target-i in a):
                if(target==2*i):
                    if(len(a[i][0:2])==2):
                        ans=a[i][0:2]
                        break

                else:
                    ans=[a[i][0],a[target-i][0]]
                    break
            


        return ans

        