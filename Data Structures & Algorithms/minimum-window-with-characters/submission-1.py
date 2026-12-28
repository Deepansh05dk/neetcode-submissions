class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count={}
        uniq=0
        curr=0

        for i in t:
            if(i not in count):
                uniq+=1
            count[i]=count.get(i,0)+1

        start=0
        end=0
        ans=len(s)+1

        ansstart=-1
        ansend=0


        while(end<len(s)):
            while(start<end and s[start] not in count):
                start+=1

            if (s[end] in count):
                count[s[end]]-=1
                if(count[s[end]]==0):
                    curr+=1


            while(curr==uniq):
                if(end-start+1<ans):
                    ansstart=start
                    ansend=end
                ans=min(ans,end-start+1)
                if(s[start] in count):
                    count[s[start]]+=1
                    if(count[s[start]]>0):
                        curr-=1
                
                start+=1
            end+=1

        if(ansstart==-1):
            return ""
        else:
            return s[ansstart:ansend+1]

            



        