class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        seen = set()
        sneak = []
        for n in nums:
            if n in seen:
                sneak.append(n)
            else:
                seen.add(n)
        return sneak
        