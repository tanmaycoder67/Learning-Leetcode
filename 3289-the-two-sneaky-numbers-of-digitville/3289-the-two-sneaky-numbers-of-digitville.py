class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        rew=[]
        for i in set(nums):
            if nums.count(i)>1:
                rew.append(i)
        return (rew)
        