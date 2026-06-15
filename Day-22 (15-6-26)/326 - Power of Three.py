class Solution(object):
    def isPowerOfThree(self, n):
        if n <= 0:
            return False
        while n > 1:
            if n % 3 != 0:
                return False
            n /= 3
        return True
    
    #recursive solution
    def isPowerOfThree(self, n):
        if n <= 0:
            return False
        if n == 1:
            return True
        if n % 3 != 0:
            return False
        return self.isPowerOfThree(n / 3)