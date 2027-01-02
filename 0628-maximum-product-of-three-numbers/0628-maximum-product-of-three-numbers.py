class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        ar = sorted(nums)
        ar = ar[::-1]
        return max((ar[0]*ar[1]*ar[2]),(ar[-1]*ar[-2]*ar[0]))
        