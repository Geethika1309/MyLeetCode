class Solution(object):
    def removeElement(self, nums, val):
        for i in range(len(nums)):
            if (nums[i] != val):
                continue
            else:
                for j in range(i+1, len(nums)):
                    if (nums[j] != val):
                        temp = nums[i]
                        nums[i] = nums[j]
                        nums[j] = temp
        length = 0
        for i in range(len(nums)):
            if (nums[i] != val):
                length+=1
        return length
        