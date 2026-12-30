#Spiral Matrix
def spiralOrder(matrix):
    m = len(matrix) # 3
    n = len(matrix[0]) # 4
    print(m,n)
    left  = 0
    down = m-1 #2 
    right = n-1 #2
    up = 0