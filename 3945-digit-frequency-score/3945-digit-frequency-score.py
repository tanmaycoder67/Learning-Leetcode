class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        p=[]
        w=[]
        pw=[]
        for i in (set(str(n))):
            w.append(int(i))
            p.append(str(n).count(str(i)))
        s=0
        for i in range(len(w)):
            s=s+int(str(w[i]*p[i]))
        return (s)