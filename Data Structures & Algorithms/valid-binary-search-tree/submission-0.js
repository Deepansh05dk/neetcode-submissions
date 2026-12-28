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
     * @return {boolean}
     */
    isValidBST(root) {
        let prev=null
        let ans=true
        const inorder=(root)=>{
            if(root===null){
                return
            }

            inorder(root.left)
            if(prev!==null){
                if(root.val<=prev) ans=false
            }
            prev=root.val
            inorder(root.right)
        }
        inorder(root)
        return ans
    }
}
