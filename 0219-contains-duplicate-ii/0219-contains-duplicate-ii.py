class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen = {}
        found = False
        for i in range(len(nums)):
            if nums[i] in seen:
                ind = seen[nums[i]]
                if abs(i - ind) <= k:
                    found = True
            seen[nums[i]] = i
        return found
        