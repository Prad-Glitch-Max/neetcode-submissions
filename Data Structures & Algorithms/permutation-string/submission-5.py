class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1="".join(sorted(s1))
        n=len(s1)
        for l in range(len(s2)-n+1):
            r=l+n
            if "".join(sorted(s2[l:r]))==s1:
                return True
        return False