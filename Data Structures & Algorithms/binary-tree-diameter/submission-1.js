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
    diameterOfBinaryTree(root) {
        let ans=0
        const depth=(root)=>{
            if(root==null){
                return 0
            }
            const left=depth(root.left)
            const right=depth(root.right)
            ans=Math.max(ans,left+right)

            return Math.max(left,right)+1
        }
        depth(root)
        return ans

    }
}
