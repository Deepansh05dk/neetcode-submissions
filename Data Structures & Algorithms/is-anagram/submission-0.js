class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        const a={}
        for (let i of s){
            if(a[i]) a[i]+=1
            else a[i]=1
        }
        let len=Object.keys(a).length
        let temp=0
        for (let i of t){
            if(a[i]){
                a[i]-=1
                if(a[i]===0) temp+=1
            }
            else return false
        }
        return temp===len
    }
}
