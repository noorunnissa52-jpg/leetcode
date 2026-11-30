class Solution:
    def checkRecord(self, s: str) -> bool:
        absence_count=0
        for char in s:
            if char=='A':
                absence_count+=1
                if absence_count>=2:
                    return False
            if "LLL" in s:
                return False
        return True
    
