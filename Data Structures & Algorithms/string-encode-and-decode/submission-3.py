class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([f"{len(w)}.{w}" for w in strs])

    def decode(self, s: str) -> List[str]:
        ans=[]
        i=0

        while(i< len(s)):
            dot = s.find(".", i)
            length = int(s[i:dot])
            start = dot + 1
            end = start + length
            ans.append(s[start:end])
            i = end
        
        return ans

            

            



