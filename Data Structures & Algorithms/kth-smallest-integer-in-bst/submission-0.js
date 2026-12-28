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
     * @param {number} k
     * @return {number}
     */
    kthSmallest(root, k) {
        let ans=null

    const inorder=(root)=>{
        if(root===null) return 
        inorder(root.left)
        if(k-1===0) ans=root.val
        k=k-1
        inorder(root.right)
    }

    inorder(root)

    return ans
    }
}
