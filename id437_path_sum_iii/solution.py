from collections import defaultdict


class Solution:
    def pathSum(self, root, targetSum: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1

        def dfs(node, cur):
            if not node:
                return 0
            cur += node.val
            cnt = prefix[cur - targetSum]
            prefix[cur] += 1
            cnt += dfs(node.left, cur)
            cnt += dfs(node.right, cur)
            prefix[cur] -= 1
            return cnt

        return dfs(root, 0)

