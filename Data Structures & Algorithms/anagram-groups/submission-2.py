class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        temp={}

        for i in strs:
            a=[0 for j in range(0,27)]

            for j in i:
                ascii=ord(j)-97
                a[ascii]+=1

            string=""
            for k in a:
                string+="-"+str(k)

            if(string in temp):
                temp[string].append(i)
            else:
                temp[string]=[i]
        
        return list(temp.values())