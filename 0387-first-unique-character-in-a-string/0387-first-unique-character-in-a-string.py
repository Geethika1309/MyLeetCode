class Solution(object):
    def firstUniqChar(self, s):
        unique = []
        for i in range(len(s)):
            if s[i] not in unique:
                if s[i] not in s[:i]:
                    unique.append(s[i])
            else:
                unique.remove(s[i])
                continue
        if not unique:
            return -1
        else:
            return s.index(unique[0])