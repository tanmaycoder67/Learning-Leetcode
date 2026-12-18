class Solution:
    def minOperations(self, n: int) -> int:
        count = 0
        arr = []

        for i in range(n):
            a = (2 * i) + 1
            arr.append(a)
        re = len(arr) // 2
        p = arr[re]
        left = 0
        right = len(arr) - 1
        while right > left:
            if arr[left] < p and arr[right] > p:
                arr[left] += 1
                arr[right] -= 1
                count += 1

            left += 1
            right -= 1
        return count
        