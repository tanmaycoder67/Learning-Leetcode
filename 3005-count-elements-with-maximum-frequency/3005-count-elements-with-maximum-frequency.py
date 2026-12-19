class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        hmap={}
        for i in nums:
            hmap[i]=hmap.get(i,0)+1
        mx=max(hmap.values())
        ans=0
        for i in hmap:
            if hmap[i]==mx:
                ans+=hmap[i]
        return (ans)
        