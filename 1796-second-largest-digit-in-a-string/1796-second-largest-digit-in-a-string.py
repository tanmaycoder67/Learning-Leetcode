class Solution:
    def secondHighest(self, s: str) -> int:
        re=set()
        for i in s:
            if i.isdigit():
                re.add(int(i))
        p=list(re)
        p.sort()
        if len(p)<2:
            return (-1)
        else:
            return (p[-2])
        