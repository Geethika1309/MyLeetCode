class Solution(object):
    def sumOfUnique(self, nums):
        freq = {}
        sum = 0
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        for key, value in freq.items():
            if value == 1:
                sum = sum + key
        return sum
        