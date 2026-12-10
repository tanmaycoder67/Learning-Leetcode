class Solution:
    def arrayChange(self, nums, operations):
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            idx = pos[old]
            nums[idx] = new
            pos[new] = idx
            del pos[old]

        return nums