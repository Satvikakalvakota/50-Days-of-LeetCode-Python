class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        for s1 in s:
            for t1 in t:
                if s1 == t1:
                    if s.count(s1) == t.count(t1):
                        break
            else:
                return False

        return True
      
        
