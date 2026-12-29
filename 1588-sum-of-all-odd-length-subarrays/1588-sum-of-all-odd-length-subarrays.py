class Solution(object):
    def sumOddLengthSubarrays(self, arr):
        subarr = []
        sum = 0
        for i in range(len(arr)):
            for j in range(i,len(arr)):
                sub = arr[i:j+1]
                n = len(sub)
                if n % 2 != 0:
                    for a in range(len(sub)):
                        sum = sum + sub[a]
                    subarr.append(sum)
                sum = 0
        for i in range(len(subarr)):
            sum = sum + subarr[i]
        return sum
        