def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here

    # create empty matrix of shape (n,m)
    m = len(a) # row of transposed
    n = len(a[0]) # col of transposed
    result = [ [0] * m for i in range(n) ]

    # fill in values
    for i in range (m):
        for j in range(n):
            result[j][i] = a[i][j]

    return result