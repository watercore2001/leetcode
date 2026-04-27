class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        m, n = len(A), len(B)

        # 始终在更短数组上二分
        if m > n:
            A, B = B, A
            m, n = n, m

        total_left = (m + n + 1) // 2
        left, right = 0, m

        while left <= right:
            i = (left + right) // 2
            j = total_left - i

            Aleft = float("-inf") if i == 0 else A[i - 1]
            Aright = float("inf") if i == m else A[i]
            Bleft = float("-inf") if j == 0 else B[j - 1]
            Bright = float("inf") if j == n else B[j]

            if Aleft > Bright:
                right = i - 1
            elif Bleft > Aright:
                left = i + 1
            else:
                if (m + n) % 2 == 1:
                    return float(max(Aleft, Bleft))
                return (max(Aleft, Bleft) + min(Aright, Bright)) / 2.0

        return 0.0

