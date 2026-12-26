class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()

        while n!=1:
            if n in seen:
                return False
            seen.add(n)
    
            curr=0
            for i in str(n):
                curr+=int(i)**2
            n=curr
            
        return True


        