class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ans=""

        i=0

        while(i<len(word1) or i<len(word2)):

            if(i>=len(word1)):
                ans+=word2[i:]
                return ans

            if(i>=len(word2)):
                ans+=word1[i:]
                return ans

            ans+=word1[i]+word2[i]
            i+=1

        return ans
