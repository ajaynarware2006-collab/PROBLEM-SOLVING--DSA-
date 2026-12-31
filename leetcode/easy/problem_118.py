#Pascal's Triangle
def generate( numRows):
    
    result = [[1]]
    if numRows == 1:
        return result
    while len(result) != numRows:
        
        temp = [None]*(len(result)+1)
        i = len(result)
        
        for j in range(len(temp)):
            if j == 0 or j == len(temp)-1:
                temp[j] = 1
            else:
                temp[j] = result[i-1][j-1] + result[i-1][j]
                
        result.append(temp)
    
    return result
print(generate(6))
                