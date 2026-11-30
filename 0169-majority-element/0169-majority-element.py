class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        n = len(nums) // 2
        seen = {}

        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1

        for key, value in seen.items():
            if value > n:
                return (key)
                break
        