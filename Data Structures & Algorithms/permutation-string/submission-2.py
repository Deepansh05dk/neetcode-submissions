class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count={}
        for i in range(0,len(s1)):
            count[s1[i]]=1+count.get(s1[i],0)
        

        reqlen=len(count)
        curr=0
        l=0
        r=0
        
        while(r<len(s2)):
            
            ch=s2[r]
             
            if(ch in count and count[ch]!=0):
                count[ch]-=1
                if(count[ch]==0):
                    curr+=1
                r+=1
                if(curr==reqlen):
                    return True

            else:
                if(ch not in count):
                    while(l<r):
                        count[s2[l]]+=1
                        l+=1
                    
                    l=r+1
                    r=r+1
                    curr=0


                else:
                    while(count[ch]==0):
                        if(count[s2[l]]==0):
                            curr-=1
                        count[s2[l]]+=1
                        l+=1
           
        return False




        