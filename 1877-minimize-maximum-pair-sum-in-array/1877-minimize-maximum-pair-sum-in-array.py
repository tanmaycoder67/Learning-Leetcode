class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()        
        maxx=0
        n=len(nums)//2
        for i in range(n):
            p=(nums[i]+nums[-(i+1)])
            maxx=max(maxx,p)
        return (maxx)
        