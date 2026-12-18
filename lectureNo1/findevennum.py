def findevennumber(low:int, high:int):
    findNumber = []
    for i in range(low, high + 1):
        if i % 2 == 0:
            findNumber.append(i)
    return findNumber
result = findevennumber(2, 20)

"""
1. Ek variable count = 0 banao.
2. List par for loop lagao.
3. i % 2 == 0 se even check karo.
4. Even milne par count += 1 karo.
5. Last mein count return karo.
    """

def counteven(low:int, high:int):
    count = 0
    for i in range(low, high + 1):
        if i % 2 == 0:
            count += 1
    return count



"""1. Ek variable maximum banao.
2. Starting mein first element store karo.
3. for loop lagao.
4. Check karo if i > maximum.
5. Maximum update karo."""

def maximumcount(max:int):
    storeElement = [50]
    for i in range(max + 1):
        if i >= max:
            storeElement.append(i)
    return storeElement

print(maximumcount(9))