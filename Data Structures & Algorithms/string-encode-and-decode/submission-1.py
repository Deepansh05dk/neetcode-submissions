class Solution:

    def encode(self, strs: List[str]) -> str:
        count=[]
        for i in strs:
            count.append(str(len(i)))

        return "-".join(count)+"#"+"".join(strs)

    def decode(self, s: str) -> List[str]:
        lengths=[]
        temp=""
        start=0
        res=[]
        for i in range(0,len(s)):
            if(s[i]=="#"):
                if(temp!=""):
                    lengths.append(int(temp))
                start=i+1
                break
            if(s[i]!="-"):
                temp+=s[i]
            else:
                lengths.append(int(temp))
                temp=""
        
        substrings = []
        index = start
        for length in lengths:
            substrings.append(s[index:index + length])
            index += length

        return substrings


                





4-4-4-4#kfkdofodf
