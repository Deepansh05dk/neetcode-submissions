class Solution:

    def encode(self, strs: List[str]) -> str:
        first=""
         
        for i in strs:
            first+=str(len(i))+"-"

        first=first[:-1]+"#"
        print(first+"".join(strs))

        return first+"".join(strs)


    def decode(self, s: str) -> List[str]:
        first=""
        for i in s:
            if(i=="#"):
                break
            first+=i

        second=s[len(first)+1:]

        first=list(map(int,first.split("-"))) if len(first)>0 else []
        ans=[]
        index = 0

        for length in first:
            ans.append(second[index:index + length])
            index += length

        return ans

            


            



