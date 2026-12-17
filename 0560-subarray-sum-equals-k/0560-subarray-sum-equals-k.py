class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        mp = {0: 1}

        prefix = 0
        count = 0

        for x in nums:

            prefix += x

            target = prefix - k

            if target in mp:
                count += mp[target]

            mp[prefix] = mp.get(prefix, 0) + 1

        return count