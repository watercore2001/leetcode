from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TreeNode:
    val: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


# ----------------------------
# DFS - Recursive
# ----------------------------
def preorder_recursive(root: Optional[TreeNode]) -> List[int]:
    ans: List[int] = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            return
        ans.append(node.val)
        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ans


def inorder_recursive(root: Optional[TreeNode]) -> List[int]:
    ans: List[int] = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            return
        dfs(node.left)
        ans.append(node.val)
        dfs(node.right)

    dfs(root)
    return ans


def postorder_recursive(root: Optional[TreeNode]) -> List[int]:
    ans: List[int] = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            return
        dfs(node.left)
        dfs(node.right)
        ans.append(node.val)

    dfs(root)
    return ans


# ----------------------------
# DFS - Iterative
# ----------------------------
def preorder_iterative(root: Optional[TreeNode]) -> List[int]:
    if not root:
        return []
    ans: List[int] = []
    stack: List[TreeNode] = [root]
    while stack:
        node = stack.pop()
        ans.append(node.val)
        # push right first so left is processed first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return ans


def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    ans: List[int] = []
    stack: List[TreeNode] = []
    cur = root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        ans.append(cur.val)
        cur = cur.right
    return ans


def postorder_iterative(root: Optional[TreeNode]) -> List[int]:
    if not root:
        return []
    ans: List[int] = []
    stack: List[TreeNode] = [root]
    while stack:
        node = stack.pop()
        ans.append(node.val)
        # reverse of root-right-left => left-right-root
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    ans.reverse()
    return ans


# ----------------------------
# BFS - Level Order
# ----------------------------
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    if not root:
        return []
    ans: List[List[int]] = []
    q: deque[TreeNode] = deque([root])
    while q:
        level_size = len(q)
        level_vals: List[int] = []
        for _ in range(level_size):
            node = q.popleft()
            level_vals.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        ans.append(level_vals)
    return ans


def build_demo_tree() -> TreeNode:
    #       1
    #      / \
    #     2   3
    #    / \   \
    #   4   5   6
    return TreeNode(
        1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3, None, TreeNode(6)),
    )


if __name__ == "__main__":
    root = build_demo_tree()

    print("preorder_recursive:", preorder_recursive(root))
    print("inorder_recursive:", inorder_recursive(root))
    print("postorder_recursive:", postorder_recursive(root))

    print("preorder_iterative:", preorder_iterative(root))
    print("inorder_iterative:", inorder_iterative(root))
    print("postorder_iterative:", postorder_iterative(root))

    print("level_order:", level_order(root))
