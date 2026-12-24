class Solution(object):
    def runningSum(self, nums):
        ans = []
        sum = 0
        for i in nums:
            sum = sum + i
            ans.append(sum)
        return ans
        