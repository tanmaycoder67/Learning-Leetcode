class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        count=0
        som=""
        for i in nums:
            som=som+str(i)
        for i in som:
            if int(i)==digit:
                count=count+1
        return (count)
        