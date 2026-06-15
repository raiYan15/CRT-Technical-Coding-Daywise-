class Solution(object):
    def isPowerOfTwo(self, n):
        #return n > 0 and (n & (n - 1)) == 0
       
        if n <= 0:
            return False
        while n > 1:
            if n % 2 != 0:
                return False
            n /= 2
        return True
    
    #recursive solution
    def isPowerOfTwo(self, n):
        if n <= 0:
            return False
        if n == 1:
            return True
        if n % 2 != 0:
            return False
        return self.isPowerOfTwo(n / 2)