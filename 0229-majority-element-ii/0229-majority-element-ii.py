class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        res=[]

        hmap={}
        for num in nums:
            hmap[num]=hmap.get(num,0)+1


        for e in hmap:
            if hmap[e]>len(nums)/3:
                res.append(e)

        return res