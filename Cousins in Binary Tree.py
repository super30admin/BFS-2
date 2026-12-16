#Problem 2

# We do a level order traversal using a queue, checking each level for x and y.
# If they are siblings (same parent), we return false immediately.
# If both found on the same level but not siblings, return true, otherwise false.

#T: O(n)
#S: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        if not root:
            return False

        q = deque([root])

        while q:
            found_x = False
            found_y = False

            for i in range(len(q)):
                curr = q.popleft()

                if curr.val == x:
                    found_x = True

                if curr.val == y:
                    found_y = True

                # checks if they have are sibbings instead of cousins.
                if curr.left and curr.right:
                    if (curr.left.val == x and curr.right.val == y) or (curr.left.val == y and curr.right.val == x):
                        return False

                # Check for x and y at the current level
                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)

            # If both are found at the same level and not siblings, they are cousins
            if found_x and found_y:
                return True

            if found_x or found_y:
                return False

        return False