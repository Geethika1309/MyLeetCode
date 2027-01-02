class Solution:
    def secondHighest(self, s: str) -> int:
        lst = []
        for i in s:
            if (i.isdigit()):
                lst.append(i)
        lst = sorted(list(set(lst)))
        if len(lst) >=2:
            return int(lst[-2])
        else:
            return -1
        