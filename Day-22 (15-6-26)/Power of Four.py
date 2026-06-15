class Solution(object):
    def isPowerofFour(self, n):
        if n <= 0:
            return False
        while n > 1:
            if n % 4 != 0:
                return False
            n /= 4
        return True
    
    #recursive solution
    def isPowerofFour(self, n):
        if n <= 0:
            return False
        if n == 1:
            return True
        if n % 4 != 0:
            return False
        return self.isPowerofFour(n / 4)