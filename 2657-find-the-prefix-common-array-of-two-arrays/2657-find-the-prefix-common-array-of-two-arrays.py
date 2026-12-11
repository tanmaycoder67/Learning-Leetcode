class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        C=[]
        for i in range(1,len(A)+1):
            s=A[:i]
            w=B[:i]
            count=0
            for j in s:
                if j in w:
                    count=count+1
            C.append(count)
        return C      