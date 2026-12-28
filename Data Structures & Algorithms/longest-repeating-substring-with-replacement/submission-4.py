class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count={}
        ans=0

        l=0
        for r in range(0,len(s)):
            count[s[r]]=count.get(s[r],0)+1

            while (r-l+1) - max(count.values()) > k:
                count[s[l]]-=1
                l+=1

            ans=max(r-l+1,ans)

        return ans
        

