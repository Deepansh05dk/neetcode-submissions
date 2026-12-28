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
                return -1
            }
            const left=depth(root.left)
            const right=depth(root.right)
            return Math.max(left,right)+1
        }


        const preorder=(root)=>{
            if(root==null){
                return 
            }
            const left=depth(root.left)
            const right=depth(root.right)
           
            ans=Math.max(ans,left+right+2)
            preorder(root.left)
            preorder(root.right)
        }

        preorder(root)
        return ans

    }
}
