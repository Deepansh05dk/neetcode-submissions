class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        a=Counter(nums)
        bucket=[[] for i in range(0,len(nums)+1)]
        ans=[]
        anscount=k

        for i in a.keys():
            bucket[a[i]].append(i)

        for j in range(len(nums),-1,-1):
            temp=bucket[j]
            for e in temp:
                if(anscount==0):
                    return ans
                ans.append(e)
                anscount-=1
        
        return ans



