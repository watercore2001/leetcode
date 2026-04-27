class Solution:
    def largestRectangleArea(self, heights):
        stack = []  # 单调递增栈，存下标
        ans = 0
        arr = [0] + heights + [0]

        for i, h in enumerate(arr):
            while stack and arr[stack[-1]] > h:
                mid = stack.pop()
                left = stack[-1]
                width = i - left - 1
                ans = max(ans, arr[mid] * width)
            stack.append(i)

        return ans
