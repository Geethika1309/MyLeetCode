class Solution(object):
    def findTheDifference(self, s, t):
        f1 = {}
        f2 = {}
        for i in s:
            if i in f1:
                f1[i] += 1
            else:
                f1[i] = 1
        for i in t:
            if i in f2:
                f2[i] += 1
            else:
                f2[i] = 1
        for i in f2:
            if i not in f1:
                return i
            elif f1[i] != f2[i]:
                return i
        