def findevennumber(low:int, high:int):
    findNumber = []
    for i in range(low, high + 1):
        if i % 2 == 0:
            findNumber.append(i)
    return findNumber

result = findevennumber(1, 20)

print(result)