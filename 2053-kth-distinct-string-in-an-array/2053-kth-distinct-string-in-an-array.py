class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        we=[]
        for i in arr:
            s=arr.count(i)
            if s==1:
                we.append(i)
        # print(we)
        if len(we)>=k:
            return(we[k-1])
        return ""