"""
How many Number Are smaller Than the Current Numbers.
    Given the array numbs . for each nums[i] find out how many number in the array are smaller
    than it , that is for each nums[i] you have to count the number of valid j's such that
    j != i and nums[j] < nums [i]
"""

class Solution():
    def SmallerThanCurrentNumber(self, nums:list[int]):
        ans = []
        for i in nums:
            c = 0
            for j in nums:
                if j<i:
                 c += 1
            ans.append(c)
        return ans

obj = Solution()

class SecondSolution():
    def SmallerthanCurNumbers(self, numbers : list[int]):
        answerthelist = []
        for i in numbers:
            count = 0
            for j in numbers:
                if j < i:
                    count += 1
            answerthelist.append(count)
        return answerthelist
    
objective = SecondSolution()

# Given an array of integers, count how many numbers are greater than 5.

class newSolution():
    def greaterthan5(self, newNumber : list[int]):
        ansNumber = []
        for i in newNumber:
            count = 0
            for j in newNumber:
                if j > 5:
                    count += 1
            ansNumber.append(count)
        return ansNumber
newobjective = newSolution()

result = newobjective.greaterthan5([2, 8, 6, 3, 9])
print(result)


        


