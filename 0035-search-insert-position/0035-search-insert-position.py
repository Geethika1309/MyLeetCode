class Solution(object):
    def searchInsert(self, nums, target):
        low = 0
        high = len(nums) - 1
        found = False
        while (low <= high):
            mid = (low + high) // 2
            if (nums[mid] == target):
                found = True
                return mid
                break
            elif (nums[mid] < target):
                low = mid + 1
            else:
                high = mid - 1
        if (found != True):
            return high + 1
