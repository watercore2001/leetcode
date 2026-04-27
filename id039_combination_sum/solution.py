class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans = []
        path = []

        def dfs(start: int, remain: int) -> None:
            if remain == 0:
                ans.append(path[:])
                return
            if remain < 0:
                return

            for i in range(start, len(candidates)):
                val = candidates[i]
                if val > remain:
                    break
                path.append(val)
                dfs(i, remain - val)  # i 而不是 i+1，表示可重复选择当前数
                path.pop()

        dfs(0, target)
        return ans

