class Solution(object):
    def toggleLightBulbs(self, bulbs):
        
        unique = []
        for i in bulbs:
            if i not in unique:
                unique.append(i)
            else:
                unique.remove(i)
                continue
        unique.sort()
        return unique