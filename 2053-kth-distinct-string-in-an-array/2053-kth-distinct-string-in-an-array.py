class Solution(object):
    def kthDistinct(self, arr, k):
        freq = {}
        unique = []
        for i in arr:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        for i in arr:
            if freq[i] == 1:
                unique.append(i)
        index = k - 1
        if len(unique) >= k:
            return unique[index]
        else:
            return ""