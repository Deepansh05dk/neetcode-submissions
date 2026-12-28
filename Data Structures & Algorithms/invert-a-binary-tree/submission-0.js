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
     * @return {TreeNode}
     */
    invertTree(root) {
        if(root==null){
            return null
        }

        const lefttree=this.invertTree(root.left)
        const righttree=this.invertTree(root.right)

        root.left=righttree
        root.right=lefttree

        return root
    }
}
