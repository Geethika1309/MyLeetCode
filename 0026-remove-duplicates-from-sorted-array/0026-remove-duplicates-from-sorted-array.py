class Solution(object):
    def removeDuplicates(self, nums):
        i = 0
        j = 1
        while (j < len(nums)):
            if (nums[i] < nums[j]):
                temp = nums[i+1]
                nums[i+1] = nums[j]
                nums[j] = temp
                i=i+1
                j=j+1
            else:
                j+=1
        return i + 1
        