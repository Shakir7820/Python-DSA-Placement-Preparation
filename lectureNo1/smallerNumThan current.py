"""
Count Odd Numbers in an Interval Range Give two non-negative integer Low and height
Return the count of Odd numbers between low and high    
"""

def CountOdds(low:int, high:int):
    count = []
    
    for i in range(low, high + 1):
        if i % 2 != 0:
            count.append(i)
    return count
        
print(CountOdds(1, 122))
