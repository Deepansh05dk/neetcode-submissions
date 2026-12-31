class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store={}
        ans=[]
        for i in strs:
            temp="".join(sorted(i))
            if(temp not in store):
                store[temp]=[]
            store[temp].append(i)

        for i,j in store.items():
            ans.append(j)
        
        return ans