class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        lit = [False] * n

        # light spreading to the right
        reach = -1
        for i in range(n):
            if lights[i] > 0:
                reach = max(reach, i + lights[i])
            if i <= reach:
                lit[i] = True

        # light spreading to the left
        reach = n
        for i in range(n - 1, -1, -1):
            if lights[i] > 0:
                reach = min(reach, i - lights[i])
            if i >= reach:
                lit[i] = True

        count = 0
        i = 0
        while i < n:
            if not lit[i]:
                count += 1
                i += 3
            else:
                i += 1
        return count