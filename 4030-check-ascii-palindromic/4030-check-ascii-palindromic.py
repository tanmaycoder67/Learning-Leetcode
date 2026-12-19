class Solution:
    def isPalindromic(self, s: str) -> bool:
        wet=""
        for i in s:
            we=ord(i)
            bii="0"+bin(we)[2:]
            wet=wet+bii
        print(wet)
        if wet==wet[::-1]:
            return True

        else:
            return False  
        