#Q No 1    Give an integer n, return  a string array answer (i, indexed) where: 
#        asnwer[i] == "FizzBuzz" if i divisible by 3 and 5
#        answer[i] == "Buzz" if i is divisible by 3
#        answer[i] == "Fizz" if i is divisible by 5
#        answer[i] == i (as a string) if none of the above conditions are true

class Solution():
    def FizzBuzz(self, n:int):
        ans = []
        
        for i in range(1, n+1):
            if i % 3 == 0 and i % 5 == 0:
                ans.append("FizzBuzz")
            elif i % 3 == 0:
                ans.append("Buzz")
            elif i % 5 == 0:
                ans.append("Fizz")
            else:
                ans.append(str(i))
        return ans
        
obj = Solution()
result = obj.FizzBuzz(5)

print(result)
                