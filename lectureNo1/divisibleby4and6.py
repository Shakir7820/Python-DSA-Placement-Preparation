"""
Q1. Divisible by 4 and 6
Given an integer n, return a string array from 1 to n:
- Divisible by both 4 and 6 → "FourSix"
- Divisible by 4 → "Four"
- Divisible by 6 → "Six"
- Otherwise → number as a string.
Example: n = 12
"""

def Divisible4and6(n=0):
    num = []
    
    for i in range(1, n+1):
        if i % 4 == 0 and i % 6 == 0:
            num.append("FourSix")
        elif i % 4 == 0:
            num.append("Four")
        elif i % 6 == 0:
            num.append("Six")
        else:
            num.append(str(i))
    return num
    
result = Divisible4and6(120)
print(result)