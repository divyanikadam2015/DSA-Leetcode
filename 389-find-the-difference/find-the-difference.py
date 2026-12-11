class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        count = Counter(s)


        for ch in t:
            if count[ch] == 0:
                return ch
            count[ch] -= 1    
        