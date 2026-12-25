class Solution(object):
    def singleNumber(self, nums):
        unique = []
        for num in nums:
            if num in unique:
                unique.remove(num)
                continue
            elif num not in unique:
                unique.append(num)
        return unique[0]
        