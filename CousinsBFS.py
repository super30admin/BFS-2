from collections import deque

class Solution:
    def isCousins(self, root, x, y):
        # I go through the tree one level at a time using a queue.
        # For each node, I keep track of its parent and check whether x and y are on the same level.
        # They are cousins only if they have the same depth but different parents.

        if not root:
            return False

        queue = deque([(root, None)])

        while queue:
            size = len(queue)
            x_parent = None
            y_parent = None

            for _ in range(size):
                node, parent = queue.popleft()

                if node.val == x:
                    x_parent = parent

                if node.val == y:
                    y_parent = parent

                if node.left:
                    queue.append((node.left, node))

                if node.right:
                    queue.append((node.right, node))

            if x_parent is not None or y_parent is not None:
                return (x_parent is not None and
                        y_parent is not None and
                        x_parent != y_parent)

        return False


# Time Complexity: O(n) - Each node is visited at most once.
# Space Complexity: O(n) - The queue can hold up to O(n) nodes.