class Solution(object):
    def uniqueOccurrences(self, arr):
        freq = {}
        lst = []
        st = set()
        for num in arr:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        for key,value in freq.items():
            lst.append(key)
            if value not in st:
                st.add(value)
        if len(lst) == len(st):
            return True
        else:
            return False        