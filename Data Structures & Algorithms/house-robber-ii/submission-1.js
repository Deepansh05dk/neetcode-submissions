class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    prevrob(nums) {
        const len=nums.length
        const ans=Array(nums.length).fill(0)
        ans[len-1]=nums[len-1]

        for (let i=len-2;i>=0;i--){
            ans[i]=Math.max(ans[i+1],nums[i]+(ans[i+2] || 0))
        }
        
        return ans[0]
    }
    rob(nums) {
        if(nums.length===0) return 0
        if(nums.length===1) return nums[0]
        const num1=[...nums]
        num1.pop()
        const num2=[...nums]
        num2.shift()

        return Math.max(this.prevrob(num1),this.prevrob(num2))
    }
}
