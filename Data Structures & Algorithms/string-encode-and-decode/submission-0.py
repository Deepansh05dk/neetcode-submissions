class Solution:

    def encode(self, strs: List[str]) -> str:
        ans=""
        for i in strs:
            ans+=str(len(i))+"."+i
        
        return ans

    def decode(self, s: str) -> List[str]:
        temp=""
        tempc=0
        ans=[]
        j=0
        print(s)

        while j < len(s):
            if(s[j]=="."):
                tempc=int(temp)
                temp=""
                ans.append(s[j+1:j+1+tempc])
                j+=tempc+1
                if(j==len(s)):
                    break
            
            temp+=s[j]
            j+=1
        
        return ans

            

            



