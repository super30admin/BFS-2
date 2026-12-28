// Time Complexity : O(n), where n is the number of nodes in the tree
// Space Complexity : O(h), where h is the height of the tree (recursion stack, not counting the result list)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// From the right side, I can see only the last node of each level.
// I use recursion (DFS) and pass the level of each node, starting with 1 for the root.
// If the node is null, I simply return.
// If my result list is smaller than the level, this is the first node I've seen there, so I add it.
// Otherwise, I overwrite the value for that level with the current node's value.
// I visit the left subtree before the right one, so the rightmost node on each level is written last.
// This also covers cases where a left node is visible because nothing on the right goes that deep.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    List<Integer> result;
    public List<Integer> rightSideView(TreeNode root) {
        result=new ArrayList<>();
        recursive(root,1);
        return result;

    }
    public void recursive(TreeNode root,int level){
        if(root==null)return;
        int lev=level;
        if(result.size()<lev){
            result.add(root.val);
        }
        else{
            result.set(lev-1,root.val);

        }
        recursive(root.left,level+1);
        recursive(root.right,level+1);
    }
}
