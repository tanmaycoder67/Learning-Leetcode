class Solution:
    def frequencySort(self, s: str) -> str:
        p=[]
        for i in set(s):
            p.append((i,s.count(i)))
        p.sort(key=lambda x: x[1], reverse=True)
        re=""
        for i in range(len(p)):
            re=re+(p[i][0]*p[i][1])
        return (re)
        