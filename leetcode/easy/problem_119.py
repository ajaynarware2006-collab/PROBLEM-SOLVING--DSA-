#Pascal's Triangle II
def getRow(rowIndex):
    result = [1]

    for i in range(rowIndex):
        result.append(1)

        for j in range(i, 0, -1):
            result[j] = result[j] + result[j-1]

    return result

        
        
print(getRow(0))
print(getRow(1))
print(getRow(2))
print(getRow(3))
print(getRow(4))
print(getRow(5))
print(getRow(6))