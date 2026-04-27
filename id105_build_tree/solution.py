class Solution:
    def buildTree(self, preorder, inorder):
        pos = {v: i for i, v in enumerate(inorder)}

        def dfs(pl, pr, il, ir):
            if pl >= pr:
                return None
            root_val = preorder[pl]
            k = pos[root_val]
            left_size = k - il
            root = TreeNode(root_val)
            root.left = dfs(pl + 1, pl + 1 + left_size, il, k)
            root.right = dfs(pl + 1 + left_size, pr, k + 1, ir)
            return root

        return dfs(0, len(preorder), 0, len(inorder))

