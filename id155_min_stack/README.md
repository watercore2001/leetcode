# ID155 Min Stack

## 我的思路
- 待补充。

## 正确思路
目标是让 `push / pop / top / getMin` 都是 `O(1)`。  
难点在 `getMin`：如果每次都遍历主栈找最小值，会变成 `O(n)`。

标准做法：维护两个栈
- `stack`：正常存所有元素
- `min_stack`：存“到当前位置为止的最小值”

### 操作设计

1. `push(val)`
- `stack.append(val)`
- `min_stack` 新栈顶应是 `min(val, min_stack[-1])`
- 如果 `min_stack` 为空，直接压入 `val`

2. `pop()`
- 两个栈都弹出一个元素（保持长度一致）

3. `top()`
- 返回 `stack[-1]`

4. `getMin()`
- 返回 `min_stack[-1]`

### 为什么正确

`min_stack[i]` 始终表示 `stack[0..i]` 的最小值。  
因此当前栈最小值一定是 `min_stack` 栈顶，且 `push/pop` 都可同步维护，时间 `O(1)`。

复杂度：
- 时间复杂度：所有操作均 `O(1)`
- 空间复杂度：`O(n)`

## 代码

