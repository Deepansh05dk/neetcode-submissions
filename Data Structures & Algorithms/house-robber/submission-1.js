class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */

    rob(nums) {
        const len=nums.length
        const ans=Array(nums.length).fill(0)
        ans[len-1]=nums[len-1]

        for (let i=len-2;i>=0;i--){
            ans[i]=Math.max(ans[i+1],nums[i]+(ans[i+2] || 0))
        }
        
        return ans[0]
    }
}
