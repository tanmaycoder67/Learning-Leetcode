class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hmap={}
        re=[]
        for i in bulbs:
            hmap[i]=hmap.get(i,0)+1
        # print(hmap)
        for i in hmap :
            if hmap[i]%2!=0:
                re.append(i)
        re.sort()
        return re