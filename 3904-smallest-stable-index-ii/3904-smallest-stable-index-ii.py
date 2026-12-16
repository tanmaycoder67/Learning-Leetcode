class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)

        maxx_s = []
        mx = nums[0]

        for i in range(n):
            mx = max(mx, nums[i])
            maxx_s.append(mx)

        ee = [0] * n
        mn = nums[-1]

        for i in range(n-1, -1, -1):
            mn = min(mn, nums[i])
            ee[i] = mn

        for i in range(n):
            if maxx_s[i] - ee[i] <= k:
                return i

        return -1