class Solution:
    def isPalindrome(self, s: str) -> bool:
        start=0
        s=''.join(char for char in s if char.isalnum())
        end=len(s)-1
        print(s)
        while(start<end):
            if(s[start].lower()!=s[end].lower()):
                return False
            start+=1
            end-=1
        return True
        