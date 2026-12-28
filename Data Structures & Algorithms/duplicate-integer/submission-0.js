class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        const a={}
        for (let i of nums){
            if(a[i]) return true
            else a[i]=1
        }
        return false
    }
}
