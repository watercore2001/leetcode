class Solution:
    def diameterOfBinaryTree(self, root) -> int:
        ans = 0

        def depth(node):
            nonlocal ans
            if not node:
                return 0
            l = depth(node.left)
            r = depth(node.right)
            ans = max(ans, l + r)
            return 1 + max(l, r)

        depth(root)
        return ans

