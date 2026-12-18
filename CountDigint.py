# Count the digits that Divide a number.
# Given an inter val divides nums if num% val == 0

# Example : input : num = 121
#           output : 2
# explanation : 121 is divided by 1 , but not 2 since 1 occure twice as a digit , we return 2

class Solution():
    def CountDigit(self, nums : int):
        demonumber = nums
        answer = 0
        while demonumber > 0:
            r = demonumber % 10
            if nums%r == 0:
                answer += 1
            demonumber //= 10
        return answer
    
objective = Solution()
result = objective.CountDigit(265)
print(result)
            