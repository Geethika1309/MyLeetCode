class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        

        freqr = {}
        freqm = {}

        for r in ransomNote:
            if r not in freqr:
                freqr[r] = 1
            else:
                freqr[r] += 1

        for m in magazine:
            if m not in freqm:
                freqm[m] = 1
            else:
                freqm[m] += 1

        result = True

        for key, value in freqr.items():

            if key not in freqm:
                result = False
                break

            elif freqm[key] < value:
                result = False
                break

        return result