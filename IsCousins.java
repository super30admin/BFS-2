//Time Complexity: O(N)
//Space Complexity:  O(H) where H is Height of tree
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
    public boolean isCousins(TreeNode root, int x, int y) {
        Queue<TreeNode> queue = new LinkedList<>();
        Queue<TreeNode> parentQueue = new LinkedList<>();
        queue.add(root);
        parentQueue.add(null);
        boolean x_found = false;
        boolean y_found = false;
        TreeNode x_parent = null;
        TreeNode y_parent = null;
        while(!queue.isEmpty()){
            int size = queue.size();
            for(int i = 0; i < size; i++){
                TreeNode curr = queue.poll();
                TreeNode parent = parentQueue.poll();
                if(curr.val == x){
                    x_found = true;
                    x_parent = parent;
                }

                if(curr.val == y){
                    y_found = true;
                    y_parent = parent;
                }

                if(curr.left != null){
                    queue.add(curr.left);
                    parentQueue.add(curr);
                }

                if(curr.right != null){
                    queue.add(curr.right);
                    parentQueue.add(curr);
                }
            }
            if(x_found && y_found) return x_parent != y_parent;
            if(x_found || y_found) return false;
        }
        return false;
    }
}