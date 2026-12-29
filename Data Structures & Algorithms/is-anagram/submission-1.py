class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s = list(s)
        t = list(t)
        sdict = defaultdict(int)
        tdict = defaultdict(int)

        for i in s:
            sdict[i] += 1
        for i in t:
            tdict[i] += 1
        for val in sdict.keys():
            if sdict[val] != tdict[val]:
                return False

        return True