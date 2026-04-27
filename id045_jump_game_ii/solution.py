class Solution:
    def jump(self, nums) -> int:
        steps = 0
        cur_end = 0
        next_end = 0

        for i in range(len(nums) - 1):
            next_end = max(next_end, i + nums[i])
            if i == cur_end:
                steps += 1
                cur_end = next_end

        return steps
