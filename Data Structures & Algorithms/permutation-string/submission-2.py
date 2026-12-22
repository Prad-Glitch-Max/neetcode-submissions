class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1="".join(sorted(s1))
        l,r=0,0
        while r<len(s2):
            r=l
            while (r-l)<len(s1):
                r+=1
            if "".join(sorted(s2[l:r]))==s1:
                return True
            l+=1
        return False