class Solution:
    def maxProduct(self, nums) -> int:
        cur_max = nums[0]
        cur_min = nums[0]
        ans = nums[0]

        for x in nums[1:]:
            a = cur_max * x
            b = cur_min * x
            cur_max = max(x, a, b)
            cur_min = min(x, a, b)
            ans = max(ans, cur_max)

        return ans
