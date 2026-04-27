# ID118 Pascal's Triangle

## 我的思路

杨辉三角每一行的两端都是 `1`，中间位置由上一行左上和右上两个数相加得到。  
所以可以一行一行构造。

## 正确思路

按行模拟构建结果：
- 第 `i` 行长度是 `i + 1`
- 先把这一行初始化成全 `1`
- 对中间位置 `j`（`1 <= j < i`），按规则计算：
  - `row[j] = res[i-1][j-1] + res[i-1][j]`
- 构造完当前行加入答案

这样从第 0 行到第 `numRows-1` 行依次生成即可。

复杂度：
- 时间复杂度：`O(numRows^2)`
- 空间复杂度：`O(numRows^2)`（结果数组）

代码见 [solution.py](D:\code\leecode\id118_pascals_triangle\solution.py)。
