#Spiral Matrix
def spiralOrder(matrix):
    m = len(matrix)
    n = len(matrix[0])

    left = 0
    right = n - 1
    top = 0
    bottom = m - 1

    result = []

    while len(result) < m * n:

        # 1. Left to Right
        for i in range(left, right + 1):
            result.append(matrix[top][i])
        top += 1

        # 2. Top to Bottom
        for i in range(top, bottom + 1):
            if len(result) == m * n:
                break
            result.append(matrix[i][right])
        right -= 1

        # 3. Right to Left
        for i in range(right, left - 1, -1):
            if len(result) == m * n:
                break
            result.append(matrix[bottom][i])
        bottom -= 1

        # 4. Bottom to Top
        for i in range(bottom, top - 1, -1):
            if len(result) == m * n:
                break
            result.append(matrix[i][left])
        left += 1

    return result
    

print(spiralOrder(matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(spiralOrder(matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))