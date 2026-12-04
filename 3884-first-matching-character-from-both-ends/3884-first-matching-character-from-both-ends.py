class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        for i in range(n):
            if s[i]==s[n-i-1]:
                #print(s[i])
                return i
                break
        return -1
        