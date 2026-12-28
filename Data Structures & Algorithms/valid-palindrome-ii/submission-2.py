class Solution:
    def valid(self,s,k,start,end):
        if(k>1):
            return False

        ans=True

        while(start<end):
            if(s[start]!=s[end]):
                return self.valid(s,k+1,start+1,end) or self.valid(s,k+1,start,end-1)
            else:
                start+=1
                end-=1

        return ans

    
    def validPalindrome(self, s: str) -> bool:
        return self.valid(s,0,0,len(s)-1)

        