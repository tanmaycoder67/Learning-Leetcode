class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hmap={}
        for i in arr:
            hmap[i]=hmap.get(i,0)+1
        # print(hmap)
        for i in hmap:
            if hmap[i]==1:
                k-=1
                if k==0:
                    return i
                    break
        return ""
        