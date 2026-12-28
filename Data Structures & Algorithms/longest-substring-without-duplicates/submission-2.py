class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr=[False for i in range(0,256)]
        start=0
        temp=0
        ans=0
        while(temp<len(s)):
            ascii=ord(s[temp])
            if(arr[ascii]):
                ans=max(ans,temp-start)
                while(start<len(s) and s[start]!=s[temp]):
                    arr[ord(s[start])]=False
                    start+=1
                start+=1
            else:
                arr[ascii]=True
            temp+=1
        ans=max(ans,temp-start)
        return ans