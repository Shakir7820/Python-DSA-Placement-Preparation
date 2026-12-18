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
    
# Given an integer num, count how many digits in the number are even.

class newSolution():
    def CountEvenNum(self, numbers : int):
        anslist = 0
        while numbers > 0:
            reminder = numbers % 10
            if reminder % 2 == 0:
                anslist += 1
            numbers //= 10
        return anslist


# Question: Count Numbers Divisible by Their Last Digit
# Given an integer array, count how many numbers are divisible by their last digit.

class okThirdLast():
    def DivisibleLastDigit(self, lastnumber: list[int]):
        counter = 0
        for i in lastnumber:
            r = i % 10 
            
            if  r != 0 and i % r == 0:
                counter += 1
        return counter
    
objective = okThirdLast()
result = objective.DivisibleLastDigit([2, 5, 4, 9, 78, 8])
print(result)
 
                
                         
                
            
             
                
        
        
        
      