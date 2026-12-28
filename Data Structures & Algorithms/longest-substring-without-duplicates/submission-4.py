class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start=0
        end=0
        a=set()
        ans=0

        while(end<len(s)):
            if(s[end] in a):
                while(s[start]!=s[end] and start<=end):
                    a.remove(s[start])
                    start+=1

                start+=1

            a.add(s[end])
            ans=max(ans,end-start+1)
            end+=1

        return ans



        