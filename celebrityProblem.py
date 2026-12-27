def celebrity(L,n):
    for i in range(n):
        is_celebrity = True
        for j in range(n):
            if i!=j:
                if L[j][i]==0 or L[i][j]==1:
                    is_celebrity = False
                    break
    if is_celebrity:
        return i
    return -1
