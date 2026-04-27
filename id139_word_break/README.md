# ID139 Word Break

## 我的思路

重点在于状态转移方程。  
从人类的角度来说，就是不断遍历 `wordDict` 中的单词，看能否进行下去。

可以把问题定义成前缀可达性：
- `dp[i]` 表示前缀 `s[:i]` 能否被拆分
- 如果存在单词 `w`，满足：
  - `i >= len(w)`
  - `dp[i-len(w)] == True`
  - `s[i-len(w):i] == w`
  那么 `dp[i] = True`

## 正确思路

用 DP 判断前缀可达性：

- `dp[i]` 表示前缀 `s[0:i]` 是否可以由字典单词拼接得到
- 初始 `dp[0] = True`（空串可达）

转移：
- 枚举结尾位置 `i`
- 再枚举切分点 `j`（`0 <= j < i`）
- 如果 `dp[j] = True` 且 `s[j:i]` 在字典中，则 `dp[i] = True`

最终答案是 `dp[len(s)]`。

优化点：
- `wordDict` 转成 `set`，查词 `O(1)`
- 记录字典里单词最大长度 `max_len`，枚举 `j` 时只看最近 `max_len` 范围，减少无效切分

复杂度：
- 时间复杂度：`O(n * L)` 到 `O(n^2)`（取决于单词长度分布，`L` 可理解为最大单词长度）
- 空间复杂度：`O(n)`

代码见 [solution.py](D:\code\leecode\id139_word_break\solution.py)。
