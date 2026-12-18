# Palindrome Number 
#   Given an integer x, return true if x is a palindrom and flase otherwise

class Solution():
    def PalindromeNumber(self, x:int):
        temp = x
        rev = 0
        
        while temp > 0:
            r = temp%10
            temp //= 10
            rev = rev * 10 + r
        return rev == x
obj = Solution()
result = obj.PalindromeNumber(121)
print(result)
            
            