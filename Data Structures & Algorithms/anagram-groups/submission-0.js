class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    sort (a){
        return a.split('').sort().join('')
    }
    groupAnagrams(strs) {
        const obj={}
        for(const i of strs){
            const sortedstr=this.sort(i)
            if(obj[sortedstr]) obj[sortedstr].push(i)
            else obj[sortedstr]=[i]
        }
        const ans=[]
        for(const i of Object.values(obj)){
            ans.push(i)
        }
        return ans
    }
}
