class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        min_diff = float('inf')
        ans = 0

        for i in range(n):
            left_sum += nums[i]
            right_sum = total - left_sum

            avg1 = left_sum // (i + 1)
            avg2 = right_sum // (n - i - 1) if i < n - 1 else 0

            diff = abs(avg1 - avg2)

            if diff < min_diff:
                min_diff = diff
                ans = i

        return ans