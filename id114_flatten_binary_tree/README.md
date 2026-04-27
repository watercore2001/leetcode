# ID114 Flatten Binary Tree to Linked List

## 我的思路
先写自己最初的想法，再去看题解。

可以先从下面这些问题开始想：

- 我在“原地修改”时，怎么避免丢失右子树？
- 每个节点最终要满足什么结构关系（`left = None`，`right` 指向下一个）？
- 是不是可以先做一遍先序遍历收集节点，再二次重连？
- 如果不用额外列表，能不能一边遍历一边改指针？

递归的想法，递归函数返回 root 和 tail，然后连起来就好
- 注意把 root.left 置为 None
- 时间复杂度：O(n) n为节点数 100%
- 空间复杂度：O(h) h为树高 19.4%

## 正确思路
Morris-like（原地迭代，O(1) 空间）的思路：
- 用 `cur` 从根开始沿着 `right` 往下走。
  - 由于 left 会被移到 right， 所以沿着 right 走就能保证遍历所有节点
- 如果 `cur.left` 不为空，找到左子树最右节点 `pre`（即先序展开后左链表的尾）。
- 把 `pre.right` 接到 `cur.right`，避免丢失原右子树。
- 再把 `cur.left` 挪到 `cur.right`，并置 `cur.left = None`。
- 然后继续 `cur = cur.right`。

这个过程等价于按先序（root-left-right）把节点原地串起来：
- 时间复杂度：O(n) 100%
- 空间复杂度：O(1) 43.77% 空间复杂度的确有所改善

