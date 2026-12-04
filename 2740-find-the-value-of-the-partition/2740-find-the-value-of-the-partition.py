class Solution:
    def findValueOfPartition(self, nums: List[int]) -> int:
        nums.sort()
        f = len(nums)//2
        return (abs(nums[f-1] - nums[f]))
                