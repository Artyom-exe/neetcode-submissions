class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tri1 = sorted(t)
        tri2 = sorted(s)

        if tri1 == tri2:
            return True
        else:
            return False
                