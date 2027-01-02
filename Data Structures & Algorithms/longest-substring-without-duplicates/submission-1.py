class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        start=0
        ans=0

        for i in range(0,len(s)):
            char=s[i]

            while(char in seen):
                seen.pop(s[start])
                start+=1
            
            seen[char]=True
            ans=max(ans,i-start+1)
        
        return ans