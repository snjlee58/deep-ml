def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    # check shape match
    if len(a[0]) != len(b):
        return -1

    # perform matmul
    m = len(a)
    p = len(a[0]) 
    n = len(b[0])

    c = [[0] * n for _ in range(m)]

    for i in range(m):
        for j in range(n):
            for k in range(p):
                c[i][j] += a[i][k] * b[k][j]
    return c