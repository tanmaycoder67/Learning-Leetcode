class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n_nums=[]
        for i in nums:
            n_nums.append(abs(i))
        minn=min(n_nums)

        # n_nums.replace(minn,10**5)
        n_nums[n_nums.index(minn)]=10**5
        n_nums.sort()
        print(n_nums[::-1][:3])
        prod=1
        for i in n_nums[::-1][:3]:
            prod*=i
        # print(n_nums)
        return (prod)
                