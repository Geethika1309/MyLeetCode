class Solution(object):
    def searchRange(self, nums, target):

        def search(findFirst):
            low, high = 0, len(nums) - 1
            pos = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    pos = mid              # save this position
                    if findFirst:
                        high = mid - 1     # keep looking left
                    else:
                        low = mid + 1      # keep looking right
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1

            return pos

        return [search(True), search(False)]