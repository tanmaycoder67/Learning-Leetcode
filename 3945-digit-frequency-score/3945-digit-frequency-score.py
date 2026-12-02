class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        p=[]
        w=[]
        pw=[]
        for i in (set(str(n))):
            w.append(int(i))
            p.append(str(n).count(str(i)))
        for i in w:
            pw.append(i*p[w.index(i)])
        return (sum(pw))
        