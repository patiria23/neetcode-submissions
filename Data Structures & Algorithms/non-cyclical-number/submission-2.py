class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()

        while n:
            if n == 1:
                return True
            
            n = self.squareSum(n)

            if n in visit:
                return False
            
            visit.add(n)
        
        return True


    def squareSum(self, n: int) -> int:
        output = 0

        while n:
            digit = n % 10
            digit = digit * digit
            output += digit
            n = n // 10
        
        return output
        