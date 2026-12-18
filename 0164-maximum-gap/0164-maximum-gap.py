class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        nums.sort()
        maxx=0
        for i in range(len(nums)-1):
            a=abs(nums[i]-nums[i+1])
            maxx=max(maxx,a)
        return (maxx)
                