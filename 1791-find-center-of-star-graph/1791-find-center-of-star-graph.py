class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        f1=edges[0][0]
        f2=edges[0][1]
        s1=edges[1][0]
        s2=edges[1][1]
        if f1==s1 or f1==s2:
            return f1
        else:
            return f2
        