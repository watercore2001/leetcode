from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        left = 0
        best_l, best_r = 0, float("inf")
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            while missing == 0:
                if right - left < best_r - best_l:
                    best_l, best_r = left, right
                c = s[left]
                need[c] += 1
                if need[c] > 0:
                    missing += 1
                left += 1
        return "" if best_r == float("inf") else s[best_l:best_r + 1]

