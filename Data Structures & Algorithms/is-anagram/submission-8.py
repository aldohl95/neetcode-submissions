class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sSeen = defaultdict(int)
        tSeen = defaultdict(int)

        for i in range(len(s)):
            sSeen[s[i]] += 1
            tSeen[t[i]] += 1
        
        if sSeen != tSeen:
            return False
        return True