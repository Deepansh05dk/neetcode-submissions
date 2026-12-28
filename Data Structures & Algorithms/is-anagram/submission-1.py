class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        uniq=0
        a={}
        for i in s:
            if i in a:
                a[i]+=1
            else:
                uniq+=1
                a[i]=1
        
        for i in t:
            if i in a and a[i]!=0:
                a[i]-=1
                if(a[i]==0):
                    uniq-=1


            else:
                return False


        return uniq==0
