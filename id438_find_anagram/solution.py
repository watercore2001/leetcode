from collections import Counter


class Solution:
    def findAnagrams(self, s: str, p: str):
        need = Counter(p)
        win = Counter()
        left = 0
        res = []
        for right, ch in enumerate(s):
            win[ch] += 1
            while win[ch] > need[ch]:
                win[s[left]] -= 1
                left += 1
            if right - left + 1 == len(p):
                res.append(left)
        return res

