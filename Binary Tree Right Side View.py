#Problem 1

# Create a queue and push the root.
# While the queue is not empty: For each node in the level, Pop it from the queue.
#                               Update row value to this node.
#                               Push its left child, then right child (if they exist).
#                               After finishing the level, append rightmost_node's value to the result.
# Append row to the level list.
# Return the levels list containing all rightmost_node values.


#T: O(n)
#S: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        level = []
        q = deque()

        if root:
            q.append(root)

        while len(q) > 0:
            row = 0
            for i in range(len(q)):
                curr = q.popleft()
                row = curr.val

                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)

            level.append(row)

        return level