class Solution:
    def checkValidString(self, s: str) -> bool:
        l=0
        r=0
        for ch in s :
            if ch == '(':
                l+=1
                r+=1
            elif ch ==')':
                l-=1
                r-=1
            else :
                l-=1
                r+=1
            if r<0 :
                return False 
            if l<0:
                l = 0
        return l==0