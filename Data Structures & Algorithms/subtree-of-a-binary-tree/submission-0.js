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
// 4 2 5 1 3

// 4 2 5 
class Solution {
    /**
     * @param {TreeNode} root
     * @param {TreeNode} subRoot
     * @return {boolean}
     */
    isSameTree(p, q) {
        if(p===null && q===null){
            return true
        }
        if(p===null) return false
        if(q===null) return false

        const lefttree=this.isSameTree(p.left,q.left)
        const righttree=this.isSameTree(p.right,q.right)

        if(lefttree && righttree && p.val===q.val) return true
        else return false
    }
    isSubtree(root, subRoot) {

        if(root===null && subRoot===null) return true
        if(root===null) return false
        if(subRoot===null) return true

        let ans=false

        const preorder=(root)=>{ 
            if(root===null) return
            if(root.val===subRoot.val){
                if(this.isSameTree(root,subRoot)){
                    ans=true
                }
            }
            preorder(root.left)
            preorder(root.right)
        }
        preorder(root)
        return ans
    }
}
