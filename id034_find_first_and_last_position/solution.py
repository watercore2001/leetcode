class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)

        def lower_bound(x: int) -> int:
            left, right = 0, n
            while left < right:
                mid = (left + right) // 2
                if nums[mid] < x:
                    left = mid + 1
                else:
                    # 重点在于 nums[mid]==x 的时候也继续往下迭代
                    right = mid
            return left

        left = lower_bound(target)
        if left == n or nums[left] != target:
            return [-1, -1]

        right = lower_bound(target + 1) - 1
        return [left, right]

