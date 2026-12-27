class Solution(object):
    def intersect(self, nums1, nums2):
        f1 = {}
        f2 = {}
        lst = []
        for num1 in nums1:
            if num1 not in f1:
                f1[num1] = 1
            else:
                f1[num1] += 1
        for num2 in nums2:
            if num2 not in f2:
                f2[num2] = 1
            else:
                f2[num2] += 1
        for key,value in f2.items():
            if key in f1:
                if f1[key] == value:
                    for i in range(value):
                        lst.append(key)
                elif f1[key] < value:
                    diff = f2[key] - f1[key]
                    for i in range(f1[key]):
                        lst.append(key)
                else:
                    diff = f1[key] - f2[key]
                    for i in range(value):
                        lst.append(key)

        return lst
        