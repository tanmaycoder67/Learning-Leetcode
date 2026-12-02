class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        p=[]
        w=[]
    
        for i in (set(str(n))):
            w.append(int(i))
            p.append(str(n).count(str(i)))
        s=0
        for i in range(len(w)):
            s=s+int(str(p[i]))*w[i]
        return (s)