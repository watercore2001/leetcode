class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans = float("-inf")

        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal ans
            if not node:
                return 0

            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)

            # 经过当前节点的“拐弯路径”
            ans = max(ans, node.val + left + right)

            # 返回给父节点的只能是单边路径
            return node.val + max(left, right)

        dfs(root)
        return ans

