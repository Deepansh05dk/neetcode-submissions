/**
 * Definition for a binary tree node.
 * class TreeNode {
 *     constructor(val = 0, left = null, right = null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    /**
     * @param {TreeNode} root
     * @return {number}
     */
    maxPathSum(root) {
        let ans=-1001


        const postorder=(root)=>{
            if(root===null) return 0

            const leftsum=postorder(root.left)
            const rightsum=postorder(root.right)
            
            
            ans=Math.max(ans,root.val+leftsum+rightsum)

            return Math.max(0,root.val+Math.max(leftsum,rightsum))
        }

        postorder(root)

        return ans

    }
}
