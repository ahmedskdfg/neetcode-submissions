class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        y=set(s)
        x=set(t)
        
        for values in s:
            z=s.count(values)
            a=t.count(values)
            if a!=z:
                    return False
                
        if x==y:
            return True
        return False


